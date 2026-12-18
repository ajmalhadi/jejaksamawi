"""Detect when each script line is spoken in Ajmal's voice-over recording.

python3 voice_timing.py <voice_file> <video-key> [out.json] [--noise -35] [--min-gap 0.45]

Writes a JSON list of [start, end] seconds, one pair per line in scripts.VIDEOS[key]["lines"],
ready for: python3 render.py <key> --timing out.json

How it works: ffmpeg silencedetect finds the pauses; speech chunks separated by short gaps are
merged until the number of chunks equals the number of script lines (the longest pauses are
kept as line boundaries). Ajmal should pause about 1 second between lines when recording.
"""
import json, re, subprocess, sys
from scripts import VIDEOS


def speech_chunks(path, noise_db=-35, min_gap=0.45):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af",
           f"silencedetect=noise={noise_db}dB:d={min_gap}", "-f", "null", "-"]
    err = subprocess.run(cmd, capture_output=True, text=True).stderr
    dur = float(re.search(r"Duration: (\d+):(\d+):([\d.]+)", err).groups()[2]) + \
        60 * float(re.search(r"Duration: (\d+):(\d+)", err).groups()[1]) + \
        3600 * float(re.search(r"Duration: (\d+)", err).groups()[0])
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    chunks, t = [], 0.0
    for s, e in zip(starts, ends + [dur] * (len(starts) - len(ends))):
        if s - t > 0.15:
            chunks.append([t, s])
        t = e
    if dur - t > 0.15:
        chunks.append([t, dur])
    return chunks


def fit(chunks, n):
    """Merge chunks across the shortest gaps until there are n of them."""
    chunks = [c[:] for c in chunks]
    if len(chunks) < n:
        raise SystemExit(f"Only {len(chunks)} spoken chunks found for {n} lines. "
                         "Re-record with ~1 s pauses, or lower --noise / --min-gap.")
    while len(chunks) > n:
        gaps = [chunks[i + 1][0] - chunks[i][1] for i in range(len(chunks) - 1)]
        i = gaps.index(min(gaps))
        chunks[i] = [chunks[i][0], chunks[i + 1][1]]
        del chunks[i + 1]
    return [[round(a, 2), round(b, 2)] for a, b in chunks]


if __name__ == "__main__":
    args = sys.argv[1:]
    noise = float(args[args.index("--noise") + 1]) if "--noise" in args else -35
    gap = float(args[args.index("--min-gap") + 1]) if "--min-gap" in args else 0.45
    pos = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or not args[i - 1].startswith("--"))]
    voice, key = pos[0], pos[1]
    out = pos[2] if len(pos) > 2 else f"timing-{key}.json"
    lines = VIDEOS[key]["lines"]
    timing = fit(speech_chunks(voice, noise, gap), len(lines))
    json.dump(timing, open(out, "w"), indent=1)
    for (sid, txt), (a, b) in zip(lines, timing):
        print(f"{a:6.2f}-{b:6.2f}  {sid:10s} {txt[:60]}")
    print("->", out)
