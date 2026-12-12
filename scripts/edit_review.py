"""Read-only edit review: find actual playback windows, never infer permission to cut."""
import argparse
import json
import math
import re
import subprocess
from pathlib import Path

from caption_treatment import CaptionTreatmentError, parse_srt
from director_contracts import sha256_file

SITES = ("视频号", "抖音", "小红书", "X", "YouTube")
NODE = re.compile(r"(?<![\d:])(\d+:\d{2}(?::\d{2})?)(?![\d:])")


def probe(path):
    """Limit inspection to local self-contained files, not playlists or URLs."""
    fmt = {".mp4": "mov", ".png": "png_pipe"}.get(path.suffix.lower(), "jpeg_pipe")
    raw = subprocess.run(
        ["ffprobe", "-v", "error", "-protocol_whitelist", "file", "-f", fmt,
         "-show_entries", "format=duration:stream=codec_type,width,height:stream_disposition=attached_pic",
         "-of", "json", "-i", str(path.resolve())],
        capture_output=True, check=True, timeout=30,
    )
    info = json.loads(raw.stdout)
    streams = info["streams"]
    video = next(s for s in streams if s["codec_type"] == "video"
                 and not s.get("disposition", {}).get("attached_pic"))
    duration = float(info["format"]["duration"]) if fmt == "mov" else None
    return video["width"], video["height"], duration, any(s["codec_type"] == "audio" for s in streams)


def seconds(value):
    total = 0
    for part in value.split(":"):
        total = total * 60 + int(part)
    return total


def subtitles(path, duration, result):
    try:
        rows = parse_srt(path)
    except CaptionTreatmentError as exc:
        result["errors"].append(f"invalid SRT (check format, timing or overlap): {exc}")
        return
    end = 0
    for i, row in enumerate(rows, 1):
        a, b, line = row["start"], row["end"], row["text"]
        if "-->" in line or not line.strip():
            result["errors"].append(f"SRT {i}: invalid text or missing separator")
        if b > duration:
            result["errors"].append(f"SRT {i}: past video duration")
        if a - end >= 3:
            result["watch"].append(["gap", end, a])
        if b - a < .55:
            result["watch"].append(["brief", a, b])
        if "\n" in line or len(line) > 20:
            result["watch"].append(["layout", a, b])
        end = b
        result["subtitles"] += 1
    if duration - end >= 3:
        result["watch"].append(["tail", end, duration])


def post(site, text, duration, result):
    errors = result["errors"]
    body = text
    if site == "X":
        if re.search(r"https?://|www\.|\b[\w-]+\.[a-z]{2,}\b", text, re.I) or len(text) * 2 > 280:
            errors.append("X: verify weighted length separately or shorten link-free copy")
    else:
        title_label = "短标题" if site == "视频号" else r"(?:笔记|视频)?标题"
        body_label = r"(?:视频)?说明" if site == "YouTube" else "正文"
        suffix = r"(?:[（(][^\n]*?[）)])?[:：]?[ \t]*\n+"
        fields = re.fullmatch(title_label + suffix + r"([^\n]+)\n+" + body_label + suffix + r"(.+)", text, re.S)
        if not fields or not fields[1].strip() or not fields[2].strip():
            errors.append(f"{site}: check separate title/body fields")
            return
        title, body = fields.groups()
        if site == "视频号" and re.search("[,，]", title):
            errors.append(f"{site}: comma in short title")
        if site == "抖音" and len(title) > 20:
            errors.append(f"{site}: title >20")
    if not body.strip():
        errors.append(f"{site}: empty post")
    # Only navigation rows, except inline X navigation. Not arbitrary clock times in prose.
    nodes = NODE.findall(body) if site == "X" else [
        m[1] for row in body.splitlines() if (m := NODE.match(row.strip()))]
    times = [seconds(node) for node in nodes]
    result["nodes"][site] = times
    if any(int(p) >= 60 for n in nodes for p in n.split(":")[1:]) or any(
            a >= b for a, b in zip(times, times[1:] + [duration])):
        errors.append(f"{site}: invalid, unordered or out-of-range nodes")
    if site == "YouTube" and times and (times[0] != 0 or len(times) < 3 or any(
            b - a < 10 for a, b in zip(times, times[1:] + [duration]))):
        errors.append("YouTube: check chapter start, count and spacing including tail")


def regular(path):
    return not path.is_symlink() and not getattr(path, "is_junction", lambda: False)() and path.is_file()


def inspect_edit(target, srt=None, expected=None):
    errors = []
    result = dict(errors=errors, watch=[], subtitles=0, nodes={}, hash_verified=False)
    if target.is_symlink() or getattr(target, "is_junction", lambda: False)():
        errors.append("linked target")
        return result
    package = target.is_dir()
    files = list(target.iterdir()) if package else [target]
    if any(not regular(f) for f in files):
        errors.append("extra directory, link or missing file")
        return result
    videos = [f for f in files if f.suffix.lower() == ".mp4"]
    if len(videos) != 1:
        errors.append("expected exactly one MP4")
        return result
    video = videos[0]
    w, h, duration, audio = probe(video)
    if not (w > 0 and h > 0 and duration and math.isfinite(duration) and duration > 0):
        errors.append("invalid video metadata")
        return result
    if not audio:
        errors.append("no audio stream")
    result["duration"] = duration
    result["size"] = [w, h]
    result["sha256"] = sha256_file(video)
    if expected is not None:
        result["hash_verified"] = result["sha256"] == expected.lower()
        if not result["hash_verified"]:
            errors.append("sha256 mismatch")
    if srt is not None:
        if not regular(srt):
            errors.append("missing or linked SRT")
        else:
            subtitles(srt, duration, result)
    if not package:
        return result

    covers = [f for f in files if f.suffix.lower() in (".png", ".jpg", ".jpeg")]
    ratios = []
    for cover in covers:
        w, h, _, _ = probe(cover)
        if w > 0 and h > 0:
            ratios.append((w // math.gcd(w, h), h // math.gcd(w, h)))
    if sorted(ratios) != [(3, 4), (4, 3)]:
        errors.append("cover pair must be 3:4 and 4:3")
    guides = [p for p in files if p.name.endswith("清单.txt")]
    if len(guides) != 1:
        errors.append("expected one guide")
    else:
        guide = guides[0].read_text(encoding="utf-8-sig")
        if video.name not in guide or any(site not in guide for site in SITES):
            errors.append("guide: verify exact video filename and five platform names")
    remaining = set(files) - set(covers + guides + videos)
    for site in SITES:
        path = target / f"{site}-发布文案.txt"
        if path not in remaining:
            errors.append(f"{site}: missing copy")
            continue
        remaining.remove(path)
        post(site, path.read_text(encoding="utf-8-sig").strip(), duration, result)
    if remaining:
        errors.append("extra files; review before handoff")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="MP4 or standard five-platform folder")
    parser.add_argument("--srt", type=Path, help="output-time SRT, outside package")
    parser.add_argument("--expected-sha256", help="digest of independently reviewed upload master")
    args = parser.parse_args()
    try:
        report = inspect_edit(args.target, args.srt, args.expected_sha256)
    except (OSError, ValueError, KeyError, StopIteration, subprocess.SubprocessError) as exc:
        report = {"errors": [f"check incomplete: {type(exc).__name__}; verify files, UTF-8 and ffprobe"]}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
