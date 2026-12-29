"""Capture reviewed, offline, synthetic product journeys. No server, account or browser profile."""
import argparse
import hashlib
import json
import math
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.parse import urlsplit

from software_demo_pilot import local_path, require, sha

ORIGIN = 'http://127.0.0.1:4173'
TYPES = {'.js': 'text/javascript', '.css': 'text/css', '.html': 'text/html',
         '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp',
         '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.mjs': 'text/javascript'}
CSP = ("default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
       "img-src 'self' data: blob:; font-src 'self' data:; base-uri 'none'; form-action 'none'")
POINTER = """() => {
 const p=document.createElement('div');
 p.style.cssText='position:fixed;z-index:2147483646;pointer-events:none;left:0;top:0;display:none;filter:drop-shadow(0 2px 3px #0006)';
 p.innerHTML='<svg width="26" height="31"><path d="M2 2V25L9 19L14 29L19 26L14 16L24 15Z" fill="#103735" stroke="white" stroke-width="2"/></svg>';
 document.body.append(p);
 document.addEventListener('mousemove',e=>{p.style.display='block';p.style.transform='translate('+e.clientX+'px,'+e.clientY+'px)'});
 document.addEventListener('pointerdown',e=>p.animate([{opacity:.25},{opacity:1}],{duration:300}));
}"""


def bundle(root, names):
    root = local_path(root)
    result = {}
    for name in names:
        path = local_path(root / name)
        require(path.is_relative_to(root) and path.relative_to(root).as_posix() == name
                and path.suffix in TYPES, 'invalid static asset')
        result['/' + name] = (path.read_bytes(), TYPES[path.suffix])
    result['/'] = result['/index.html']
    return result


def fingerprint(plan, files, channel):
    inputs = [plan, channel, sha(Path(__file__)),
              {k: hashlib.sha256(v[0]).hexdigest() for k, v in files.items()}]
    return hashlib.sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()


def validate(plan):
    require(plan['mode'] == 'offline-demo' and plan['version'].strip(), 'identify reviewed build')
    require(0 < plan['duration'] <= 90 and 0 < len(plan['steps']) <= 30, 'limit scene length')
    require(all(type(n) is int and 240 <= n <= 1920 for n in (plan['width'], plan['height'])),
            'invalid viewport')
    seen = set()
    last = -1
    for step in plan['steps']:
        require(step['op'] in ('show', 'click') and step['target'].strip(), 'unsupported action')
        require(step['id'].strip() and step['id'] not in seen, 'unique event IDs required')
        seen.add(step['id'])
        require(last <= step['at'] < plan['duration'] and step['at'] >= 0, 'invalid timing')
        last = step['at']
        if step['op'] == 'click':
            require(step['result'].strip() and step['result'] != step['target'], 'missing result')
    require(any(s['op'] == 'click' for s in plan['steps']), 'no real operation')


def locate(page, step):
    if step.get('button'):
        loc = page.get_by_role('button', name=step['target'], exact=True)
    else:
        loc = page.get_by_text(step['target'], exact=True)
    if 'index' in step:
        loc = loc.nth(step['index'])
    return loc


def box(page, loc):
    loc.wait_for(state='visible', timeout=3000)
    b = loc.bounding_box()
    w, h = page.viewport_size['width'], page.viewport_size['height']
    require(b and 0 <= b['x'] + b['width']/2 < w and 0 <= b['y'] + b['height']/2 < h
            and loc.evaluate('(e)=>{const b=e.getBoundingClientRect();return e.contains(document.elementFromPoint(b.x+b.width/2,b.y+b.height/2))}'),
            'target center outside viewport or covered')
    return [round(b[k], 2) for k in ('x', 'y', 'width', 'height')]


def perform(page, plan):
    page.goto(ORIGIN, wait_until='load')
    page.set_default_timeout(4000)
    locate(page, plan['steps'][0]).wait_for(state='visible')
    page.evaluate(POINTER)
    page.wait_for_timeout(360)
    start = time.monotonic()
    events = []

    def clock():
        return round(time.monotonic() - start, 3)

    def wait(t):
        page.wait_for_timeout(max(1, (t - clock()) * 1000))

    for step in plan['steps']:
        wait(step['at'])
        event = {'id': step['id'], 'op': step['op'], 'target': step['target'], 'start': clock()}
        loc = locate(page, step)
        if 'scrollTo' in step:
            loc.evaluate("(el,y)=>window.scrollBy({top:el.getBoundingClientRect().top-y,behavior:'smooth'})",
                         step['scrollTo'])
            page.wait_for_timeout(950)
        x, y, w, h = event['box'] = box(page, loc)
        page.mouse.move(x+w/2, y+h/2, steps=16)
        event['action'] = clock()
        if step['op'] == 'click':
            result = page.get_by_text(step['result'], exact=not step.get('contains', False))
            require(not any(item.is_visible() for item in result.all()), 'expected result already visible')
            loc.click(timeout=2200)
            result.wait_for(state='visible')
            page.wait_for_timeout(800)
            if step.get('reveal'):
                result.scroll_into_view_if_needed()
                page.wait_for_timeout(450)
            event['feedback'] = box(page, result)
            event['result'] = step['result']
        event['settled'] = clock()
        events.append(event)
        print(event, flush=True)
    require(clock() + .45 < plan['duration'], 'insufficient feedback hold; revise timing')
    wait(plan['duration'] + .4)
    return events, clock()


def capture(plan, files, out, channel):
    from playwright.sync_api import sync_playwright

    def serve(route):
        u = urlsplit(route.request.url)
        if (route.request.method != 'GET' or f'{u.scheme}://{u.netloc}' != ORIGIN
                or u.path not in files or u.query):
            return route.abort()
        body, kind = files[u.path]
        route.fulfill(body=body, content_type=kind, headers={'Content-Security-Policy': CSP})

    size = {k: plan[k] for k in ('width', 'height')}
    data = [{'name': k, 'value': v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}
            for k, v in plan.get('syntheticStorage', {}).items()]
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=channel, args=['--disable-background-networking',
                                                           '--disable-sync', '--no-proxy-server'])
        context = browser.new_context(
            storage_state={'cookies': [], 'origins': [{'origin': ORIGIN, 'localStorage': data}]},
            offline=True, service_workers='block', accept_downloads=False, viewport=size,
            record_video_dir=out, record_video_size=size, locale=plan.get('locale', 'en-US'))
        context.route('**/*', serve)
        context.route_web_socket('**/*', lambda ws: ws.close())
        page = context.new_page()
        page.on('popup', lambda popup: popup.close())
        try:
            events, elapsed = perform(page, plan)
            require(page.url.startswith(ORIGIN + '/'), 'navigation left the build')
        finally:
            context.close()
            browser.close()
        clip = Path(page.video.path())
    info = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=width,height',
        '-of', 'json', str(clip)]))
    length = float(info['format']['duration'])
    require(math.isfinite(length) and length >= elapsed and info['streams'][0] == size,
            'incomplete clip or unexpected size')
    return dict(file=clip.name, sha256=sha(clip), seconds=length, viewport=size, events=events,
                approximateLead=round(length - elapsed, 3))


def verify_cached(receipt, key, plan):
    old = json.loads(receipt.read_text('utf8'))
    path = local_path(receipt.parent / old['file'])
    require(old['schema'] == 'offline-demo/1' and old['status'] == 'pending-review'
            and old['version'] == plan['version'] and old['key'] == key
            and path.parent == receipt.parent and path.suffix == '.webm'
            and path.name == old['file'] and sha(path) == old['sha256'], 'invalid cached proof')
    fields = ('id', 'op', 'target', 'result')
    expected = [[s.get(k) for k in fields] for s in plan['steps']]
    require(expected == [[e.get(k) for k in fields] for e in old['events']], 'changed evidence')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('plan', type=Path)
    ap.add_argument('build', type=Path)
    ap.add_argument('out', type=Path)
    ap.add_argument('--channel', choices=['msedge', 'chrome', 'chromium'], default='chromium')
    ap.add_argument('--confirm-demo-capture', required=True, action='store_true')
    args = ap.parse_args()
    plan = json.loads(local_path(args.plan).read_text('utf-8-sig'))
    if 'fixture' in plan:
        base = local_path(args.plan).parent
        fixture = local_path(base / plan['fixture']['file'])
        require(fixture.parent == base and fixture.suffix == '.json', 'use adjacent demo JSON')
        plan.setdefault('syntheticStorage', {})[plan['fixture']['key']] = json.loads(fixture.read_text('utf-8-sig'))
    validate(plan)
    files = bundle(args.build, plan['assets'])
    key = fingerprint(plan, files, args.channel)
    out = local_path(args.out) / key
    receipt = out/'capture.json'
    if receipt.is_file():
        verify_cached(receipt, key, plan)
        print('reuse', receipt)
        return
    out.parent.mkdir(parents=True, exist_ok=True)
    require(not out.exists(), 'existing incomplete proof; inspect and use a fresh destination')
    scratch = Path(tempfile.mkdtemp(dir=out.parent, prefix='pending-'))
    print('working directory', scratch, flush=True)
    result = capture(plan, files, scratch, args.channel)
    result.update(schema='offline-demo/1', key=key, version=plan['version'], status='pending-review')
    with (scratch / receipt.name).open('x', encoding='utf8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    verify_cached(scratch / receipt.name, key, plan)
    require(not out.exists(), 'concurrent capture; keep both')
    scratch.rename(out)
    print(receipt)


if __name__ == '__main__':
    main()
