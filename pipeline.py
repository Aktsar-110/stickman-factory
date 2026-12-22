#!/usr/bin/env python3
"""Stickman Factory — free, code-first animated video pipeline."""

import argparse

from pathlib import Path
from engine.project import build_project
from engine.renderer import render_project


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("--idea", required=True)

    parser.add_argument(
        "--format",
        choices=["portrait", "landscape"],
        default="portrait"
    )

    parser.add_argument("--duration", type=int, default=45)

    parser.add_argument(
        "--language",
        choices=["ar", "en"],
        default="ar"
    )

    parser.add_argument(
        "--output",
        default="output/final.mp4"
    )

    parser.add_argument("--preview", action="store_true")

    parser.add_argument("--voice", action="store_true")

    args = parser.parse_args()

    print("=" * 40)
    print("STICKMAN FACTORY")
    print("=" * 40)

    project = build_project(
        idea=args.idea,
        format_name=args.format,
        duration=max(12, min(args.duration, 300)),
        language=args.language,
        preview=args.preview,
        voice=args.voice,
    )

    output = Path(args.output)

    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    render_project(project, output)

    print("SUCCESS:", output)


if __name__ == "__main__":
    main()
