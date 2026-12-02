# Blockchain Learn — ManimGL Videos

This folder contains the ManimGL source for the Blockchain Learn visual lessons.

## Episode 01: How Blockchain Works

The first lesson introduces:
1. Transactions and blocks
2. Cryptographic hashes
3. Previous-hash linking
4. Tamper detection
5. Network consensus

### Requirements

- Python 3.10+
- FFmpeg
- ManimGL (the original 3Blue1Brown engine)

Install the engine:

```bash
python -m pip install manimgl
```

Render from the repository root:

```bash
manimgl manim/episode_01_blockchain.py BlockchainIntro -w
```

ManimGL is distinct from Manim Community Edition. This project uses the original `manimgl` package and `manimlib` API.

The animation is an educational model. It intentionally omits implementation-specific details such as fork choice, mempool policy, difficulty adjustment, and proof-of-stake validator selection.


## Episode 01 narration

The English voiceover script and production notes are in [audio/](./audio/). The intended narration is a natural, conversational female voice using the project owner's selected Speechma Sky voice.

The MP3 is not committed because it has not yet been generated and its redistribution terms have not been verified. Once the owner supplies an approved `episode_01_narration.mp3`, follow [audio/README.md](./audio/README.md) to combine it with the rendered animation using FFmpeg.
