from pathlib import Path


def stamp(seconds):

    ms = int(seconds * 1000)

    hours = ms // 3600000
    ms %= 3600000

    minutes = ms // 60000
    ms %= 60000

    seconds = ms // 1000
    ms %= 1000

    return (
        f"{hours:02}:"
        f"{minutes:02}:"
        f"{seconds:02},"
        f"{ms:03}"
    )


def write_srt(project, path):

    current = 0

    rows = []

    for index, scene in enumerate(
        project.scenes,
        1
    ):

        rows += [

            str(index),

            (
                f"{stamp(current)} --> "
                f"{stamp(current + scene.seconds)}"
            ),

            scene.narration,

            ""
        ]

        current += scene.seconds

    Path(path).write_text(
        "\n".join(rows),
        encoding="utf-8"
    )
