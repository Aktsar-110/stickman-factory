from PIL import Image, ImageDraw

from controller import CharacterController
from character import CharacterStyle


WIDTH = 960
HEIGHT = 540

character1 = CharacterController(
    name="Ali",
    style=CharacterStyle(
        shirt=(55, 105, 166)
    ),
    scale=1.65,
    x=340,
    y=470
)

character2 = CharacterController(
    name="Hassan",
    style=CharacterStyle(
        shirt=(164, 83, 78)
    ),
    scale=1.65,
    x=650,
    y=470,
    facing=-1
)

character1.play("wave", talking=True)

character2.play("idle")

for frame in range(180):

    t = frame / 30

    if 2 < t < 4:

        character1.play("point", talking=True)

        character2.play("think", talking=False)

    elif t >= 4:

        character1.play("idle", talking=False)

        character2.play("laugh", talking=True)

    image = Image.new(
        "RGB",
        (WIDTH, HEIGHT),
        (235, 239, 244)
    )

    draw = ImageDraw.Draw(image)

    draw.rectangle(
        (0, 390, WIDTH, HEIGHT),
        fill=(218, 224, 230)
    )

    draw.line(
        (0, 390, WIDTH, 390),
        fill=(185, 194, 204),
        width=3
    )

    character1.tick_and_draw(image, 1/30)

    character2.tick_and_draw(image, 1/30)

    image.save(
        f"output/frame_{frame:04d}.png"
    )

print("Animation completed!")
