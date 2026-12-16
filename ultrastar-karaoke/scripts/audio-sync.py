#!/usr/bin/env python3
"""Compare the timing of two local audio tracks using several excerpts."""

import argparse
import subprocess

import numpy as np
from scipy import signal


RATE = 4000


def decode(path):
    audio = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-ac", "1",
        "-ar", str(RATE), "-f", "f32le", "-",
    ])
    samples = np.frombuffer(audio, dtype="<f4")
    return signal.sosfilt(signal.butter(2, 70, "high", fs=RATE, output="sos"), samples)


def match(reference, comparison, start, length, radius):
    template = reference[start:start + length].copy()
    template -= template.mean()
    begin = start - radius
    search = comparison[begin:start + length + radius]
    cross = signal.correlate(search, template, mode="valid")
    sums = np.r_[0, np.cumsum(search)]
    squares = np.r_[0, np.cumsum(search**2)]
    variance = squares[length:] - squares[:-length] - (sums[length:] - sums[:-length])**2 / length
    scores = cross / np.maximum(np.sqrt(np.maximum(variance, 0) * (template @ template)), 1e-12)
    peak = int(np.argmax(scores))
    return (peak - radius) / RATE, float(scores[peak])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", help="The audio used by the chart")
    parser.add_argument("comparison", help="The proposed video's file, still with its soundtrack")
    parser.add_argument("--max-offset", type=float, default=3, help="Look this many seconds in either direction")
    args = parser.parse_args()
    if not 0 < args.max_offset <= 60:
        parser.error("--max-offset must be between 0 and 60 seconds")

    reference, comparison = map(decode, (args.reference, args.comparison))
    length = 6 * RATE
    radius = round(args.max_offset * RATE)
    first = radius + 2 * RATE
    last = min(len(reference), len(comparison)) - radius - length - 2 * RATE
    if last - first < 12 * RATE:
        parser.error("Not enough common audio to compare six excerpts")

    matches = []
    for start in np.linspace(first, last, 6, dtype=int):
        offset, score = match(reference, comparison, start, length, radius)
        matches.append((offset, score))
        print(f"{start / RATE:7.2f}s  video offset {offset:+.4f}s  correlation {score:.3f}")

    offsets, scores = np.asarray(matches).T
    reliable = scores >= 0.65
    if reliable.sum() >= 5 and np.ptp(offsets[reliable]) <= 0.025:
        print(f"Consistent offset: {np.median(offsets[reliable]):+.3f}s")
        return 0
    print("No reliable constant offset established. Check for edits or a different recording.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
