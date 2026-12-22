from PIL import Image, ImageDraw, ImageFont

from .character import draw_character

import math
import os


def font(size, bold=False):

    candidates = [

        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if bold else
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",

        "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
        if bold else
        "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf"

    ]

    for path in candidates:

        if os.path.exists(path):

            try:
                return ImageFont.truetype(path, size)

            except Exception:
                pass

    return ImageFont.load_default()


def _gradient(size, top, bottom):

    width, height = size

    strip = Image.new("RGB", (1, height))

    pixels = strip.load()

    for y in range(height):

        q = y / max(1, height - 1)

        color = tuple(
            int(top[i] * (1 - q) + bottom[i] * q)
            for i in range(3)
        )

        pixels[0, y] = color

    return strip.resize(
        (width, height),
        Image.Resampling.BILINEAR
    )


def _prop(draw, name, cx, cy, scale=1):

    if name == "flag":

        draw.line(
            (cx, cy - 100 * scale,
             cx, cy + 10 * scale),
            fill=(35, 35, 40),
            width=max(2, int(5 * scale))
        )

        draw.polygon(
            [
                (cx, cy - 98 * scale),
                (cx + 65 * scale, cy - 82 * scale),
                (cx, cy - 65 * scale)
            ],
            fill=(185, 50, 55)
        )

    elif name == "microphone":

        draw.line(
            (cx, cy, cx, cy + 48 * scale),
            fill=(35, 35, 40),
            width=max(2, int(5 * scale))
        )

        draw.rounded_rectangle(
            (
                cx - 10 * scale,
                cy - 25 * scale,
                cx + 10 * scale,
                cy + 8 * scale
            ),
            radius=max(1, int(8 * scale)),
            fill=(65, 75, 90)
        )

    elif name == "papers":

        for i in range(3):

            draw.rectangle(
                (
                    cx - 28 * scale + i * 5,
                    cy - 30 * scale + i * 4,
                    cx + 28 * scale + i * 5,
                    cy + 35 * scale + i * 4
                ),
                fill=(245, 240, 220),
                outline=(70, 70, 75),
                width=2
            )

    elif name == "tank":

        draw.rectangle(
            (
                cx - 75 * scale,
                cy - 20 * scale,
                cx + 75 * scale,
                cy + 25 * scale
            ),
            fill=(73, 91, 73),
            outline=(30, 40, 35),
            width=3
        )

        draw.rectangle(
            (
                cx - 35 * scale,
                cy - 40 * scale,
                cx + 30 * scale,
                cy - 18 * scale
            ),
            fill=(88, 105, 78),
            outline=(30, 40, 35),
            width=2
        )

        draw.rectangle(
            (
                cx + 10 * scale,
                cy - 36 * scale,
                cx + 95 * scale,
                cy - 29 * scale
            ),
            fill=(45, 55, 45)
        )

        for x in (
            cx - 48 * scale,
            cx,
            cx + 48 * scale
        ):

            draw.ellipse(
                (
                    x - 15 * scale,
                    cy + 12 * scale,
                    x + 15 * scale,
                    cy + 42 * scale
                ),
                fill=(35, 40, 35)
            )

    elif name == "newspaper":

        draw.rectangle(
            (
                cx - 42 * scale,
                cy - 52 * scale,
                cx + 42 * scale,
                cy + 52 * scale
            ),
            fill=(245, 242, 224),
            outline=(45, 45, 50),
            width=3
        )

        draw.text(
            (cx - 30 * scale, cy - 40 * scale),
            "NEWS",
            font=font(max(10, int(13 * scale)), True),
            fill=(40, 40, 45)
        )

        for y in (-12, 2, 16):

            draw.line(
                (
                    cx - 28 * scale,
                    cy + y * scale,
                    cx + 28 * scale,
                    cy + y * scale
                ),
                fill=(90, 90, 90),
                width=2
            )

    elif name == "chair":

        draw.rectangle(
            (
                cx - 42 * scale,
                cy - 55 * scale,
                cx + 42 * scale,
                cy - 45 * scale
            ),
            fill=(130, 75, 45)
        )

        draw.rectangle(
            (
                cx - 40 * scale,
                cy - 100 * scale,
                cx - 30 * scale,
                cy - 48 * scale
            ),
            fill=(130, 75, 45)
        )

        draw.line(
            (
                cx - 30 * scale,
                cy - 45 * scale,
                cx - 38 * scale,
                cy + 28 * scale
            ),
            fill=(95, 55, 35),
            width=max(3, int(8 * scale))
        )

        draw.line(
            (
                cx + 30 * scale,
                cy - 45 * scale,
                cx + 38 * scale,
                cy + 28 * scale
            ),
            fill=(95, 55, 35),
            width=max(3, int(8 * scale))
        )


def render_frame(
    project,
    scene,
    scene_index,
    local_t,
    global_t
):

    w = project.width
    h = project.height

    palettes = {

        "palace": ((24, 39, 66), (75, 91, 116)),
        "podium": ((27, 50, 77), (107, 126, 147)),
        "office": ((43, 44, 59), (111, 91, 83)),
        "street": ((30, 49, 58), (126, 102, 79)),
        "newsroom": ((18, 29, 43), (66, 89, 104)),
        "stage": ((41, 28, 55), (119, 68, 73))

    }

    top, bottom = palettes.get(
        scene.visual,
        palettes["stage"]
    )

    image = _gradient(
        (w, h),
        top,
        bottom
    )

    draw = ImageDraw.Draw(image, "RGBA")

    for i in range(5):

        x = int(w * (i + 0.5) / 5)

        draw.ellipse(
            (
                x - w * 0.13,
                h * 0.08,
                x + w * 0.13,
                h * 0.72
            ),
            fill=(255, 220, 160, 13)
        )

    ground = int(h * 0.78)

    draw.rectangle(
        (0, ground, w, h),
        fill=(18, 24, 34, 255)
    )

    if scene.visual == "palace":

        for x in (w * 0.18, w * 0.5, w * 0.82):

            draw.rectangle(
                (
                    x - w * 0.07,
                    h * 0.24,
                    x + w * 0.07,
                    ground
                ),
                fill=(48, 57, 77),
                outline=(170, 150, 120),
                width=3
            )

            draw.arc(
                (
                    x - w * 0.07,
                    h * 0.15,
                    x + w * 0.07,
                    h * 0.38
                ),
                180,
                360,
                fill=(205, 180, 130),
                width=5
            )

        draw.polygon(
            [
                (w * 0.1, h * 0.24),
                (w * 0.5, h * 0.08),
                (w * 0.9, h * 0.24)
            ],
            fill=(80, 64, 69)
        )

    elif scene.visual == "podium":

        draw.rectangle(
            (w * 0.08, h * 0.15, w * 0.92, h * 0.22),
            fill=(135, 43, 52)
        )

        for i in range(7):

            x = w * (0.12 + i * 0.12)

            draw.ellipse(
                (x - 7, h * 0.18 - 7,
                 x + 7, h * 0.18 + 7),
                fill=(235, 205, 125)
            )

    elif scene.visual == "street":

        for i in range(7):

            x = i * w / 7

            building_height = h * (
                0.25 + (i % 3) * 0.08
            )

            draw.rectangle(
                (
                    x,
                    ground - building_height,
                    x + w / 10,
                    ground
                ),
                fill=(39, 56, 70)
            )

            for yy in range(
                int(ground - building_height + 20),
                ground - 20,
                35
            ):

                draw.rectangle(
                    (x + 10, yy, x + 22, yy + 13),
                    fill=(210, 178, 112, 100)
                )

    elif scene.visual == "newsroom":

        draw.rectangle(
            (w * 0.08, h * 0.12, w * 0.92, h * 0.36),
            fill=(10, 19, 31),
            outline=(90, 145, 165),
            width=4
        )

        draw.text(
            (w * 0.13, h * 0.18),
            "BREAKING • UPDATE",
            font=font(max(18, int(w * 0.035)), True),
            fill=(245, 205, 95)
        )

    draw.rectangle(
        (0, ground, w, h),
        fill=(21, 27, 37)
    )

    draw.line(
        (0, ground, w, ground),
        fill=(210, 175, 105),
        width=max(2, int(h * 0.004))
    )

    prop_x = int(
        w * (0.78 if scene_index % 2 == 0 else 0.22)
    )

    _prop(
        draw,
        scene.prop,
        prop_x,
        int(h * 0.55),
        min(w, h) / 1000
    )

    scale = min(w, h) / 760

    center = int(w * 0.48)

    pose = {
        "look": "think",
        "speech": "speech",
        "argue": "angry",
        "surprise": "surprise",
        "react": "sad",
        "laugh": "laugh"
    }.get(scene.action, "idle")

    draw_character(
        image,
        center,
        ground,
        scale=scale * 1.05,
        role="leader",
        pose=pose,
        t=global_t,
        label="LEADER"
    )

    if scene_index in (2, 3, 4):

        draw_character(
            image,
            int(w * 0.23),
            ground,
            scale=scale * 0.82,
            role="general",
            pose="point" if scene_index == 3 else "idle",
            t=global_t * 0.9,
            label="GENERAL"
        )

    margin = int(w * 0.06)

    draw.rounded_rectangle(
        (
            margin,
            int(h * 0.055),
            w - margin,
            int(h * 0.15)
        ),
        radius=18,
        fill=(8, 14, 24, 175),
        outline=(238, 194, 105, 180),
        width=2
    )

    title_font = font(
        max(18, int(w * 0.038)),
        True
    )

    title_box = draw.textbbox(
        (0, 0),
        scene.heading,
        font=title_font
    )

    title_width = title_box[2] - title_box[0]

    draw.text(
        (
            (w - title_width) / 2,
            int(h * 0.08)
        ),
        scene.heading,
        font=title_font,
        fill=(255, 239, 205)
    )

    caption = scene.narration

    caption_font = font(
        max(18, int(w * 0.033))
    )

    box_y = int(h * 0.84)

    draw.rounded_rectangle(
        (
            margin,
            box_y,
            w - margin,
            int(h * 0.96)
        ),
        radius=18,
        fill=(5, 10, 18, 218),
        outline=(255, 255, 255, 45),
        width=2
    )

    words = caption.split()

    lines = []
    line = ""

    for word in words:

        trial = (line + " " + word).strip()

        box = draw.textbbox(
            (0, 0),
            trial,
            font=caption_font
        )

        if box[2] <= w - 2 * margin - 35:

            line = trial

        else:

            if line:
                lines.append(line)

            line = word

    if line:
        lines.append(line)

    lines = lines[:3]

    line_height = int(h * 0.042)

    y = box_y + (
        int(h * 0.12) - len(lines) * line_height
    ) // 2

    for text_line in lines:

        box = draw.textbbox(
            (0, 0),
            text_line,
            font=caption_font
        )

        text_width = box[2] - box[0]

        draw.text(
            (
                (w - text_width) / 2,
                y
            ),
            text_line,
            font=caption_font,
            fill=(255, 255, 255)
        )

        y += line_height

    total = len(project.scenes)

    draw.rectangle(
        (0, h - 8, w, h),
        fill=(255, 255, 255, 45)
    )

    progress = (
        scene_index + local_t / scene.seconds
    ) / total

    draw.rectangle(
        (0, h - 8, int(w * progress), h),
        fill=(232, 177, 77)
    )

    return image
