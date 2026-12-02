# Episode 01 Voiceover

This folder contains the approved English narration and local voice-generation workflow for **How Blockchain Works**.

## Voice

The default narrator is Kokoro's `af_sky`: a female American-English preset. It is a built-in synthetic voice, not a clone of Speechma's Sky voice.

- Model: [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
- Inference code: [Kokoro GitHub](https://github.com/hexgrad/kokoro)
- Browser demo: [Kokoro TTS demo](https://huggingface.co/spaces/hexgrad/Kokoro-TTS)
- Model weights are published under Apache-2.0; review the current model card and dependency licenses before redistribution.

## Generate narration locally

Requirements: Python 3.10+ and the packages listed in [requirements-tts.txt](./requirements-tts.txt).

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r manim/audio/requirements-tts.txt
python manim/audio/generate_narration.py
```

The first run downloads the model and voice assets. It writes `episode_01_narration.wav` beside this README. The output is 24 kHz mono PCM audio.

Optional settings:

```bash
python manim/audio/generate_narration.py --voice af_sky --speed 0.94
python manim/audio/generate_narration.py --voice af_heart --output /tmp/narration.wav
```

Available voice names can change with model releases; see the [official voice catalog](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md).

## Render and combine the video

Render the ManimGL scene from the repository root:

```bash
manimgl manim/episode_01_blockchain.py BlockchainIntro -w
```

Then pass the actual rendered MP4 path to the mux script:

```bash
bash manim/audio/mux_narration.sh path/to/BlockchainIntro.mp4
```

The default output is `manim/audio/episode_01_narrated.mp4`. You can choose another output path as the second argument.

Review the result for narration timing and pronunciation before publishing. The script pads the audio if it ends before the animation; it does not retime the animation to match the narration.

## Generated files

Generated WAV and MP4 files are local build artifacts and should not be committed by default. See `.gitignore`.

## Download a rendered video from GitHub

The repository includes a GitHub Actions workflow that renders the animation, generates the Kokoro `af_sky` narration, combines them, and publishes the MP4 as a downloadable workflow artifact.

1. Open the repository's [Actions tab](https://github.com/rjaysolamo/blockchain-learn/actions/workflows/build-episode-01-video.yml).
2. Select **Build Episode 01 Video**.
3. Choose **Run workflow** and run it on `main`.
4. Wait for the run to finish successfully.
5. Open the completed run and download the **blockchain-learn-episode-01** artifact.

The artifact is a ZIP containing the MP4 and is retained by GitHub Actions for 14 days. A push changing files under `manim/` also triggers a new build automatically.
