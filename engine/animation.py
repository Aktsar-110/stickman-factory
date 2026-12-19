import os
import math

from PIL import Image, ImageDraw, ImageFont

from engine.scenes import HERO, FRIEND


WIDTH = 720
HEIGHT = 1280

FPS = 24
DURATION = 5

TOTAL_FRAMES = FPS * DURATION


def get_font(size):

    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "arial.ttf"
    ]

    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except:
            pass

    return ImageFont.load_default()


def draw_background(draw):

    draw.rectangle(
        (0, 0, WIDTH, HEIGHT),
        fill=(250, 250, 250)
    )

    # Ground
    draw.line(
        (0, 950, WIDTH, 950),
        fill=(180, 180, 180),
        width=3
    )


def create_scene(frame, idea):

    image = Image.new(
        "RGB",
        (WIDTH, HEIGHT),
        (250, 250, 250)
    )

    draw = ImageDraw.Draw(image)

    draw_background(draw)

    title_font = get_font(28)

    draw.text(
        (35, 65),
        idea[:55],
        fill=(30, 30, 30),
        font=title_font
    )

    # Animation timing
    t = frame / FPS

    # Hero movement
    hero_x = int(220 + 25 * math.sin(t * 2))
    hero_y = 450

    HERO.draw(
        draw,
        hero_x,
        hero_y,
        pose="walking",
        frame=frame,
        expression="happy"
    )

    # Friend
    friend_x = 490
    friend_y = 450

    FRIEND.draw(
        draw,
        friend_x,
        friend_y,
        pose="waving",
        frame=frame,
        expression="happy"
    )

    return image


def generate_frames(idea):

    os.makedirs(
        "output/frames",
        exist_ok=True
    )

    print("Generating animation frames...")

    for frame in range(TOTAL_FRAMES):

        image = create_scene(
            frame,
            idea
        )

        image.save(
            f"output/frames/{frame:04d}.png"
        )

    print(f"Generated {TOTAL_FRAMES} frames.")
