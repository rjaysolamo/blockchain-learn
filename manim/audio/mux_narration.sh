#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 || $# -gt 2 ]]; then
  echo "Usage: $0 <rendered-video.mp4> [output.mp4]" >&2
  exit 2
fi

video="$1"
output="${2:-manim/audio/episode_01_narrated.mp4}"
audio="manim/audio/episode_01_narration.wav"

if [[ ! -f "$video" ]]; then
  echo "Video not found: $video" >&2
  exit 1
fi
if [[ ! -f "$audio" ]]; then
  echo "Narration not found: $audio" >&2
  echo "Run: python manim/audio/generate_narration.py" >&2
  exit 1
fi
if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "FFmpeg is required but was not found in PATH." >&2
  exit 1
fi

mkdir -p "$(dirname "$output")"
ffmpeg -hide_banner -y -i "$video" -i "$audio" \
  -filter_complex "[1:a]apad[a]" \
  -map 0:v:0 -map "[a]" \
  -c:v copy -c:a aac -b:a 192k -shortest \
  -movflags +faststart "$output"

echo "Created narrated video: $output"
