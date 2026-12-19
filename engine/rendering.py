import subprocess
import os


def render_video():

    os.makedirs("output", exist_ok=True)

    command = [
        "ffmpeg",
        "-y",

        "-framerate", "24",

        "-i",
        "output/frames/%04d.png",

        "-c:v",
        "libx264",

        "-preset",
        "ultrafast",

        "-crf",
        "23",

        "-pix_fmt",
        "yuv420p",

        "-movflags",
        "+faststart",

        "output/stickman.mp4"
    ]

    print("Rendering MP4 video...")

    subprocess.run(
        command,
        check=True
    )

    print("Video completed!")
