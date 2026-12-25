from pathlib import Path

import subprocess
import shutil

from .scene import render_frame
from .subtitles import write_srt
from .audio import make_voice


def render_project(project, output):

    ffmpeg = shutil.which("ffmpeg")

    if not ffmpeg:

        raise RuntimeError(
            "FFmpeg not found. "
            "Install FFmpeg and add it to PATH."
        )

    work = Path(project.output_dir)

    frames = work / "frames"

    frames.mkdir(
        parents=True,
        exist_ok=True
    )

    # Remove old frames
    for old_frame in frames.glob("frame_*.jpg"):
        old_frame.unlink()

    fps = project.fps

    frame_number = 0

    print("Rendering frames...")

    for scene_index, scene in enumerate(
        project.scenes
    ):

        count = max(
            1,
            round(scene.seconds * fps)
        )

        for n in range(count):

            local_time = n / fps

            image = render_frame(
                project,
                scene,
                scene_index,
                local_time,
                frame_number / fps
            )

            if image.mode == "RGBA":
                image = image.convert("RGB")
            elif image.mode != "RGB":
                image = image.convert("RGB")
            image.save(
                frames / f"frame_{frame_number:06d}.jpg",
                quality=88
            )

            frame_number += 1

        print(
            f"Scene {scene_index + 1}/"
            f"{len(project.scenes)} complete"
        )

    subtitle_file = work / "captions.srt"

    write_srt(
        project,
        subtitle_file
    )

    voice = make_voice(
        project,
        work
    )

    output = Path(output)

    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    command = [

        ffmpeg,

        "-y",

        "-framerate",
        str(fps),

        "-i",
        str(frames / "frame_%06d.jpg")

    ]

    if voice and voice.exists():

        command += [
            "-i",
            str(voice),
            "-shortest"
        ]

    else:

        command += [

            "-f",
            "lavfi",

            "-i",
            "anullsrc=channel_layout=stereo:sample_rate=44100",

            "-shortest"

        ]

    command += [

        "-c:v",
        "libx264",

        "-preset",
        "veryfast",

        "-crf",
        "21",

        "-pix_fmt",
        "yuv420p",

        "-c:a",
        "aac",

        "-b:a",
        "128k",

        "-movflags",
        "+faststart",

        str(output)

    ]

    print("Creating MP4 video...")

    subprocess.run(
        command,
        check=True
    )

    print(
        f"Rendered {frame_number} frames "
        f"at {fps} FPS."
    )
