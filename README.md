# Stickman Factory

A code-first stickman animation pipeline.

## Features

- Procedural stickman characters
- Six-scene storyboard
- Arabic and English
- Portrait and landscape video
- FFmpeg rendering
- Optional online voice
- GitHub Actions support

## Requirements

- Python 3.10+
- FFmpeg
- Pillow

## Run

```bash
pip install -r requirements.txt

python pipeline.py \
  --idea "A fictional president faces a political crisis" \
  --format portrait \
  --duration 45 \
  --language en
