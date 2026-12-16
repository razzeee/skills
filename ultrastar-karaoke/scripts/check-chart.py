#!/usr/bin/env python3
"""Check the structure and local media of an absolute, solo UltraStar draft."""

import argparse
import math
from pathlib import Path
import re


NOTE = re.compile(r"([:*FRG]) +(\d+) +(\d+) +(-?\d+) (.+)")
BREAK = re.compile(r"- +(\d+)(?: +(\d+))?")


def check(path, duration):
    lines = path.read_text(encoding="utf-8").splitlines()
    headers = {}
    in_body = False
    ended = False
    end = boundary = notes = scored = golden = phrases = 0
    has_phrase = False
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        if ended:
            raise ValueError(f"line {number}: content after E")
        if not in_body and line.startswith("#"):
            key, _, value = line[1:].partition(":")
            headers[key.upper()] = value.strip()
            continue
        in_body = True
        if line == "E" and has_phrase:
            ended = True
            phrases += 1
            continue
        separator = BREAK.fullmatch(line)
        if separator and has_phrase:
            boundary = int(separator[2] or separator[1])
            if not end <= int(separator[1]) <= boundary:
                raise ValueError(f"line {number}: line break overlaps a note or runs backwards")
            has_phrase = False
            phrases += 1
            continue
        note = NOTE.fullmatch(line)
        if not note:
            raise ValueError(f"line {number}: invalid note or phrase marker")
        kind, start, length, pitch, lyric = note.groups()
        start, length, pitch = int(start), int(length), int(pitch)
        if not length or start < max(end, boundary) or not 0 <= pitch + 60 <= 127 or not lyric.strip():
            raise ValueError(f"line {number}: invalid pitch, timing, or lyric")
        end = start + length
        notes += 1
        scored += kind != "F"
        golden += kind in {"*", "G"}
        has_phrase = True
    if not ended or not scored:
        raise ValueError("the chart needs scored notes and a final E")
    if headers.get("RELATIVE", "").lower() == "yes":
        raise ValueError("this checker requires absolute timing")
    for key in ("TITLE", "ARTIST", "BPM"):
        if not headers.get(key):
            raise ValueError(f"missing #{key}")
    audio = headers.get("AUDIO") or headers.get("MP3")
    if not audio:
        raise ValueError("missing #AUDIO or #MP3")
    for filename in (audio, *(headers.get(tag) for tag in ("VIDEO", "COVER", "VOCALS", "INSTRUMENTAL"))):
        if filename and not (path.parent / filename).is_file():
            raise ValueError(f"missing local media: {filename}")

    bpm = float(headers["BPM"].replace(",", "."))
    gap = float(headers.get("GAP", "0").replace(",", ".")) / 1000
    if not math.isfinite(bpm) or bpm <= 0 or not math.isfinite(gap):
        raise ValueError("invalid BPM or GAP")
    finish = gap + end * 15 / bpm
    if duration is not None:
        if not math.isfinite(duration) or duration <= 0:
            raise ValueError("audio duration must be positive and finite")
        if not 0 < finish <= duration:
            raise ValueError(f"last note ({finish:.3f}s) is outside the recording ({duration:.3f}s)")
    preview = headers.get("PREVIEWSTART", headers.get("PREVIEW"))
    if preview is not None:
        seconds = float(preview.replace(",", "."))
        if not math.isfinite(seconds) or not 0 <= seconds < (duration if duration is not None else finish):
            raise ValueError("preview start is outside the song")
    medley_start = headers.get("MEDLEYSTARTBEAT")
    medley_end = headers.get("MEDLEYENDBEAT")
    if medley_start is not None or medley_end is not None:
        if medley_start is None or medley_end is None or not 0 <= int(medley_start) < int(medley_end) <= end:
            raise ValueError("medley needs ordered start and end beats inside the chart")
    return f"{notes} notes ({scored} scored, {golden} golden), {phrases} phrases, final note ends at {finish:.3f}s"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chart", type=Path)
    parser.add_argument("--duration", type=float, help="Duration of the audio in seconds")
    args = parser.parse_args()
    try:
        print(check(args.chart, args.duration))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{args.chart}: {error}\n")


if __name__ == "__main__":
    main()
