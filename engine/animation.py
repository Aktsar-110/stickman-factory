import os

from PIL import Image, ImageDraw, ImageFont

from engine.scenes import HERO, FRIEND
from engine.animation_controller import AnimationController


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


def gradient_background():

    image = Image.new("RGB", (WIDTH, HEIGHT))
    pixels = image.load()

    top = (100, 190, 245)
    bottom = (220, 240, 255)

    for y in range(HEIGHT):

        ratio = y / HEIGHT

        color = tuple(
            int(top[i] * (1-ratio) + bottom[i] * ratio)
            for i in range(3)
        )

        for x in range(WIDTH):
            pixels[x, y] = color

    return image


def draw_cloud(draw, x, y):

    color = (255, 255, 255)

    draw.ellipse((x, y, x+90, y+55), fill=color)
    draw.ellipse((x+30, y-25, x+100, y+50), fill=color)
    draw.ellipse((x+65, y, x+140, y+55), fill=color)


def draw_building(draw, x, width, height, color):

    ground = 850
    top = ground - height

    draw.rectangle((x, top, x+width, ground), fill=color)

    draw.rectangle(
        (x-8, top-12, x+width+8, top),
        fill=(65, 85, 110)
    )

    for wx in range(x+15, x+width-10, 35):
        for wy in range(top+25, ground-20, 45):
            draw.rounded_rectangle(
                (wx, wy, wx+18, wy+25),
                radius=3,
                fill=(255, 220, 130)
            )


def draw_tree(draw, x, y):

    draw.rectangle((x-8, y, x+8, y+100), fill=(120, 75, 40))
    draw.ellipse((x-45, y-75, x+45, y+15), fill=(65, 160, 85))
    draw.ellipse((x-30, y-110, x+40, y-20), fill=(75, 180, 95))


def draw_city(image):

    draw = ImageDraw.Draw(image)

    draw.ellipse((520, 100, 630, 210), fill=(255, 220, 100))

    draw_cloud(draw, 80, 180)
    draw_cloud(draw, 330, 260)

    buildings = [
        (0, 125, 280, (120, 155, 185)),
        (125, 120, 360, (100, 140, 175)),
        (245, 135, 310, (145, 165, 185)),
        (380, 120, 400, (110, 150, 185)),
        (510, 115, 300, (135, 160, 185)),
        (625, 95, 350, (100, 135, 170))
    ]

    for building in buildings:
        draw_building(draw, *building)

    draw.rectangle((0, 850, WIDTH, 980), fill=(105, 190, 105))

    draw_tree(draw, 90, 830)
    draw_tree(draw, 620, 830)

    draw.rectangle((0, 960, WIDTH, 1050), fill=(210, 210, 210))
    draw.rectangle((0, 1050, WIDTH, HEIGHT), fill=(65, 70, 80))

    for x in range(0, WIDTH, 180):
        draw.rectangle((x, 1135, x+90, 1145), fill=(255, 255, 255))


def draw_shadow(draw, x, y):

    draw.ellipse(
        (x-65, y-10, x+65, y+15),
        fill=(120, 130, 130)
    )


def get_character_action(frame, character):

    seconds = frame / FPS

    if character == "hero":

        if seconds < 2:
            return "walking", "happy"

        elif seconds < 3:
            return "idle", "normal"

        else:
            return "talking", "happy"

    else:

        if seconds < 2:
            return "idle", "normal"

        elif seconds < 3:
            return "waving", "happy"

        else:
            return "idle", "happy"


def create_scene(frame, idea, hero_controller, friend_controller):

    image = gradient_background()

    draw_city(image)

    draw = ImageDraw.Draw(image)

    font = get_font(27)

    draw.rounded_rectangle(
        (30, 35, WIDTH-30, 100),
        radius=18,
        fill=(255, 255, 255)
    )

    draw.text(
        (50, 52),
        idea[:40],
        fill=(35, 45, 65),
        font=font
    )

    seconds = frame / FPS

    hero_action, hero_expression = get_character_action(
        frame, "hero"
    )

    friend_action, friend_expression = get_character_action(
        frame, "friend"
    )

    hero_controller.set_action(hero_action, frame)
    friend_controller.set_action(friend_action, frame)

    hero_state = hero_controller.get_state(frame)
    friend_state = friend_controller.get_state(frame)

    hero_x = int(220 + 20 * min(seconds / 2, 1))
    friend_x = 490

    character_y = 700

    draw_shadow(draw, hero_x, 970)
    draw_shadow(draw, friend_x, 970)

    HERO.draw(
        draw,
        hero_x,
        character_y,
        pose=hero_action,
        frame=frame,
        expression=hero_expression,
        animation_state=hero_state
    )

    FRIEND.draw(
        draw,
        friend_x,
        character_y,
        pose=friend_action,
        frame=frame,
        expression=friend_expression,
        animation_state=friend_state
    )

    return image


def generate_frames(idea):

    os.makedirs("output/frames", exist_ok=True)

    print("Initializing animation controllers...")

    hero_controller = AnimationController(FPS)
    friend_controller = AnimationController(FPS)

    print("Generating animated cartoon scene...")

    for frame in range(TOTAL_FRAMES):

        image = create_scene(
            frame,
            idea,
            hero_controller,
            friend_controller
        )

        image.save(
            f"output/frames/{frame:04d}.png"
        )

    print("Animation frames generated successfully.")
