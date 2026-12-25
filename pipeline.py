#!/usr/bin/env python3
"""Stickman Factory — free, code-first animated video pipeline."""
import argparse
from pathlib import Path
from pathlib import Path
from engine.project import build_project
from engine.renderer import render_project

def main():
    p = argparse.ArgumentParser(description="Create a stickman story video.")
    p.add_argument("--idea", required=True, help="Video idea or story premise")
    p.add_argument("--format", choices=["portrait", "landscape"], default="portrait")
    p.add_argument("--duration", type=int, default=45, help="Target duration in seconds")
    p.add_argument("--language", choices=["ar", "en"], default="ar")
    p.add_argument("--output", default="output/final.mp4")
    p.add_argument("--preview", action="store_true", help="Render a short preview")
    p.add_argument("--voice", action="store_true", help="Try optional online Edge TTS voice")
    p.add_argument("--images", default="", help="Folder of still images, one image per scene, sorted by filename")
    args = p.parse_args()

    image_paths = []
    if args.images:
        image_dir = Path(args.images)
        if not image_dir.is_dir():
            p.error(f"Images folder does not exist: {image_dir}")
        image_paths = sorted([x for x in image_dir.iterdir() if x.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}])
        if not image_paths:
            p.error(f"No PNG/JPG/WEBP images found in: {image_dir}")
        print(f"Loaded {len(image_paths)} still image(s).")

    project = build_project(
        idea=args.idea,
        format_name=args.format,
        duration=max(12, min(args.duration, 300)),
        language=args.language,
        preview=args.preview,
        voice=args.voice,
        image_paths=image_paths,
    )
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    render_project(project, output)
    print(f"\nDONE: {output.resolve()}")

if __name__ == "__main__":
    main()
