from dataclasses import dataclass, asdict
from pathlib import Path
import json
import re


@dataclass
class Scene:
    heading: str
    narration: str
    visual: str
    action: str
    expression: str
    prop: str
    seconds: float


@dataclass
class Project:
    idea: str
    width: int
    height: int
    fps: int
    language: str
    scenes: list
    output_dir: str
    voice: bool = False


def _split_idea(idea):

    clean = re.sub(r"\s+", " ", idea.strip())

    return clean[:180] or "A surprising political story"


def make_scenes(idea, language, duration):

    topic = _split_idea(idea)

    if language == "ar":

        beats = [

            (
                "المشهد الأول | البداية",
                f"تبدأ الحكاية مع {topic}. كل شيء يبدو هادئاً… أكثر من اللازم.",
                "palace",
                "look",
                "thinking",
                "flag"
            ),

            (
                "المشهد الثاني | الوعود",
                "وعود كبيرة، خطابات أطول، وتصفيق لا ينتهي. يبدو أن الجميع سعيد أمام الكاميرات.",
                "podium",
                "speech",
                "happy",
                "microphone"
            ),

            (
                "المشهد الثالث | التوتر",
                "لكن خلف الأبواب، بدأت الخلافات تكبر. الاجتماعات أصبحت أطول والوجوه أكثر عبوساً.",
                "office",
                "argue",
                "angry",
                "papers"
            ),

            (
                "المشهد الرابع | المفاجأة",
                "ثم حدث ما لم يكن في جدول الأعمال: تغيرت قواعد اللعبة، وظهر لاعبون جدد.",
                "street",
                "surprise",
                "surprised",
                "tank"
            ),

            (
                "المشهد الخامس | النتيجة",
                "في لحظة، تحولت الشعارات إلى أسئلة: من المسؤول؟ وماذا سيحدث غداً؟",
                "newsroom",
                "react",
                "sad",
                "newspaper"
            ),

            (
                "المشهد السادس | الخلاصة",
                "والدرس؟ السلطة قد تبدو ثابتة… إلى أن تكتشف أن الكرسي ليس مثبتاً بالأرض!",
                "stage",
                "laugh",
                "laugh",
                "chair"
            ),

        ]

    else:

        beats = [

            (
                "The Setup",
                f"It begins with {topic}. Everything looks calm… almost too calm.",
                "palace",
                "look",
                "thinking",
                "flag"
            ),

            (
                "The Promises",
                "Big promises, longer speeches, and endless applause.",
                "podium",
                "speech",
                "happy",
                "microphone"
            ),

            (
                "The Tension",
                "Behind closed doors, disagreements grow.",
                "office",
                "argue",
                "angry",
                "papers"
            ),

            (
                "The Twist",
                "Then comes the plot twist nobody had on the calendar.",
                "street",
                "surprise",
                "surprised",
                "tank"
            ),

            (
                "The Fallout",
                "The slogans turn into questions: who is in charge?",
                "newsroom",
                "react",
                "sad",
                "newspaper"
            ),

            (
                "The Takeaway",
                "Power can look permanent… until you learn the chair has wheels.",
                "stage",
                "laugh",
                "laugh",
                "chair"
            ),

        ]

    per_scene = max(4.0, duration / len(beats))

    return [
        Scene(*beat, per_scene)
        for beat in beats
    ]


def build_project(
    idea,
    format_name="portrait",
    duration=45,
    language="ar",
    preview=False,
    voice=False
):

    width, height = (
        (720, 1280)
        if format_name == "portrait"
        else (1280, 720)
    )

    if preview:
        duration = min(duration, 18)

    scenes = make_scenes(
        idea,
        language,
        duration
    )

    project = Project(
        idea,
        width,
        height,
        24,
        language,
        scenes,
        "rendered/work",
        voice
    )

    output = Path(project.output_dir)

    output.mkdir(
        parents=True,
        exist_ok=True
    )

    storyboard = {
        "idea": idea,
        "format": format_name,
        "scenes": [
            asdict(scene)
            for scene in scenes
        ]
    }

    (output / "storyboard.json").write_text(
        json.dumps(
            storyboard,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    return project
