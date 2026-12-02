# Episode 01 Voiceover

This folder contains the approved English narration for **How Blockchain Works**.

## Voice direction

Use a natural, conversational female English narrator. The intended reference is the **Sky** voice selected by the project owner in Speechma. Keep the delivery warm, clear, confident, and educational, with short natural pauses between sections. Avoid exaggerated announcer delivery.

The narration text is in [episode_01_narration.txt](./episode_01_narration.txt).

## Generate the narration

1. Open Speechma and select the Sky voice.
2. Set the language/accent to English (US), if available.
3. Paste the narration text and generate the speech.
4. Listen through once and check technical terms such as *cryptographic*, *hash*, and *consensus*.
5. Export the result as `episode_01_narration.mp3` and place it in this folder.

The generated MP3 is intentionally not included in this commit: it must be generated and supplied by the project owner. No substitute robotic voice is bundled.

## Combine narration with the rendered animation

After rendering the ManimGL scene, run FFmpeg with the actual paths to the video and narration:

```bash
ffmpeg -i path/to/BlockchainIntro.mp4 \
  -i manim/audio/episode_01_narration.mp3 \
  -filter_complex "[1:a]apad[a]" \
  -map 0:v:0 -map "[a]" \
  -c:v copy -c:a aac -b:a 192k -shortest \
  manim/audio/episode_01_narrated.mp4
```

This keeps the animation video stream unchanged, encodes the narration as AAC, and pads the audio with silence if the narration ends before the video. Review the finished video for timing before publishing.

## Audio asset policy

Do not commit generated audio unless its license and redistribution terms are confirmed. Keep local generated files out of Git unless the project owner explicitly approves publishing them.
