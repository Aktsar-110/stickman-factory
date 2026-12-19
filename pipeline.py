import argparse

from engine.animation import generate_frames
from engine.rendering import render_video


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--idea",
        required=True
    )

    args = parser.parse_args()

    print("=" * 40)
    print("STICKMAN FACTORY")
    print("=" * 40)

    print("Idea:", args.idea)

    # Step 1
    generate_frames(args.idea)

    # Step 2
    render_video()

    print("=" * 40)
    print("SUCCESS!")
    print("=" * 40)


if __name__ == "__main__":
    main()
