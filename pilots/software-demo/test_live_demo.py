import json
import tempfile
import unittest
from pathlib import Path

from live_demo import bundle, fingerprint, sha, validate, verify_cached


class CaptureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.plan = dict(mode='offline-demo', version='example', width=960, height=540, duration=5,
                         steps=[dict(id='item', op='click', target='Open', result='Details', at=1)])
        (self.root/'index.html').write_text('<main></main>')

    def test_build_and_scene_invalidate(self):
        validate(self.plan)
        files = bundle(self.root, ['index.html'])
        key = fingerprint(self.plan, files, 'chrome')
        self.assertNotEqual(key, fingerprint(dict(self.plan, duration=6), files, 'chrome'))
        (self.root/'index.html').write_text('<article></article>')
        self.assertNotEqual(key, fingerprint(self.plan, bundle(self.root, ['index.html']), 'chrome'))

    def test_reject_unsafe_paths(self):
        for name in ('../index.html', 'https://example.invalid', '.env'):
            with self.subTest(name=name), self.assertRaises((ValueError, OSError)):
                bundle(self.root, [name])

    def test_real_change(self):
        for field in [dict(op='submit'), dict(result='Open'), dict(at=6), dict(result='')]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate(dict(self.plan, steps=[dict(self.plan['steps'][0], **field)]))

    def test_cache_bound_to_task(self):
        path = self.root/'capture.json'
        media = self.root/'a.webm'
        media.write_bytes(b'fixture')
        data = dict(schema='offline-demo/1', key='k', status='pending-review', events=self.plan['steps'],
                    version='example', file=media.name, sha256=sha(media))
        path.write_text(json.dumps(data))
        verify_cached(path, 'k', self.plan)
        for change in [dict(status='rejected'), dict(key='other'), dict(version='old'), dict(events=[]),
                       dict(events=[dict(data['events'][0], result='other')]), dict(sha256='invalid')]:
            path.write_text(json.dumps(dict(data, **change)))
            with self.subTest(change=change), self.assertRaises(ValueError):
                verify_cached(path, 'k', self.plan)


if __name__ == '__main__':
    unittest.main()
