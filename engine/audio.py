from pathlib import Path
import asyncio


async def _edge(text, output, language):

    import edge_tts

    voice = (
        "ar-SA-HamedNeural"
        if language == "ar"
        else "en-US-GuyNeural"
    )

    await edge_tts.Communicate(
        text,
        voice
    ).save(str(output))


def make_voice(project, output_dir):

    if not project.voice:
        return None

    try:

        import edge_tts

    except ImportError:

        print(
            "Optional voice disabled: "
            "install edge-tts to enable it."
        )

        return None

    target = Path(output_dir) / "voice.mp3"

    narration = " ".join(
        scene.narration
        for scene in project.scenes
    )

    try:

        asyncio.run(
            _edge(
                narration,
                target,
                project.language
            )
        )

        return target

    except Exception as exc:

        print(
            "Voice generation unavailable; "
            f"continuing without voice: {exc}"
        )

        return None
