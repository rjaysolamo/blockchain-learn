#!/usr/bin/env python3
"""Generate Episode 01 narration locally with Kokoro TTS."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro import KPipeline

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_TEXT = Path(__file__).with_name("episode_01_narration.txt")
DEFAULT_OUTPUT = Path(__file__).with_name("episode_01_narration.wav")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_TEXT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--voice", default="af_sky", help="Kokoro voice, default: af_sky")
    parser.add_argument("--speed", type=float, default=0.94)
    args = parser.parse_args()

    if not args.input.is_file():
        parser.error(f"narration file not found: {args.input}")
    if not 0.5 <= args.speed <= 2.0:
        parser.error("--speed must be between 0.5 and 2.0")

    narration = args.input.read_text(encoding="utf-8").strip()
    if not narration:
        parser.error("narration file is empty")

    pipeline = KPipeline(lang_code="a")
    segments: list[np.ndarray] = []
    for _, _, audio in pipeline(narration, voice=args.voice, speed=args.speed):
        if audio is not None and len(audio):
            segments.append(np.asarray(audio, dtype=np.float32))

    if not segments:
        raise RuntimeError("Kokoro returned no audio segments")

    waveform = np.concatenate(segments)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    sf.write(args.output, waveform, 24_000, subtype="PCM_16")
    duration = len(waveform) / 24_000
    print(f"Wrote {args.output} ({duration:.1f}s, voice={args.voice})")


if __name__ == "__main__":
    main()
