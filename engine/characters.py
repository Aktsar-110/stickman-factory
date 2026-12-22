from PIL import ImageDraw
import math


PALETTES = {

    "hero": {
        "skin": (245, 196, 158),
        "hair": (40, 35, 42),
        "shirt": (35, 115, 170),
        "pants": (39, 49, 67),
        "accent": (245, 190, 55)
    },

    "leader": {
        "skin": (229, 174, 137),
        "hair": (45, 37, 31),
        "shirt": (126, 47, 55),
        "pants": (50, 48, 58),
        "accent": (220, 184, 90)
    },

    "general": {
        "skin": (199, 151, 116),
        "hair": (35, 35, 35),
        "shirt": (66, 100, 75),
        "pants": (47, 59, 48),
        "accent": (205, 174, 75)
    },

    "crowd": {
        "skin": (225, 177, 139),
        "hair": (53, 42, 37),
        "shirt": (104, 91, 151),
        "pants": (45, 51, 66),
        "accent": (220, 180, 70)
    },

}


def draw_character(
    image,
    x,
    ground,
    scale=1.0,
    role="hero",
    pose="idle",
    t=0,
    facing=1,
    label=None
):

    d = ImageDraw.Draw(image)

    c = PALETTES.get(
        role,
        PALETTES["hero"]
    )

    s = scale

    bob = (
        math.sin(t * 3.2) * 3 * s
        if pose in ("idle", "talk", "laugh")
        else 0
    )

    swing = (
        math.sin(t * 7) * 18 * s
        if pose == "walk"
        else 0
    )

    cx = x

    d.ellipse(
        (
            cx - 40 * s,
            ground - 8 * s,
            cx + 42 * s,
            ground + 5 * s
        ),
        fill=(0, 0, 0, 45)
    )

    hip_y = ground - 82 * s + bob

    for side in (-1, 1):

        offset = side * 11 * s

        dx = swing * side if pose == "walk" else 0

        knee = (
            cx + offset + dx * 0.45,
            ground - 42 * s + bob
        )

        ankle = (
            cx + offset + dx,
            ground - 7 * s
        )

        d.line(
            (
                cx + offset,
                hip_y,
                knee[0],
                knee[1],
                ankle[0],
                ankle[1]
            ),
            fill=(35, 35, 42),
            width=max(3, int(13 * s))
        )

        d.line(
            (
                cx + offset,
                hip_y,
                knee[0],
                knee[1],
                ankle[0],
                ankle[1]
            ),
            fill=c["pants"],
            width=max(2, int(8 * s))
        )

        d.rounded_rectangle(
            (
                ankle[0] - 2 * s,
                ankle[1] - 4 * s,
                ankle[0] + 24 * s,
                ankle[1] + 5 * s
            ),
            radius=max(1, int(4 * s)),
            fill=(32, 32, 38)
        )

    top = ground - 145 * s + bob

    d.rounded_rectangle(
        (
            cx - 25 * s,
            top,
            cx + 25 * s,
            ground - 77 * s + bob
        ),
        radius=max(1, int(10 * s)),
        fill=c["shirt"],
        outline=(35, 35, 42),
        width=max(1, int(2 * s))
    )

    d.polygon(
        [
            (cx, top + 5 * s),
            (cx - 5 * s, top + 30 * s),
            (cx, top + 38 * s),
            (cx + 5 * s, top + 30 * s)
        ],
        fill=c["accent"]
    )

    arm_angle = {
        "wave": -42,
        "speech": -24,
        "point": -55,
        "angry": 20,
        "surprise": -65,
        "laugh": -25
    }.get(pose, 8)

    for side in (-1, 1):

        shoulder = (
            cx + side * 21 * s,
            top + 13 * s
        )

        elbow = (
            cx + side * 34 * s,
            top + 37 * s +
            (arm_angle * s * 0.25 if side == 1 else 0)
        )

        hand = (
            cx + side * 39 * s,
            top + 59 * s +
            (arm_angle * s * 0.55 if side == 1 else 0)
        )

        if pose == "wave" and side == 1:

            elbow = (
                cx + side * 30 * s,
                top - 5 * s
            )

            hand = (
                cx + side * 34 * s,
                top - 42 * s +
                math.sin(t * 8) * 5 * s
            )

        if pose == "point" and side == 1:

            elbow = (
                cx + side * 38 * s,
                top - 5 * s
            )

            hand = (
                cx + side * 66 * s,
                top - 10 * s
            )

        d.line(
            (shoulder, elbow, hand),
            fill=(35, 35, 42),
            width=max(3, int(11 * s)),
            joint="curve"
        )

        d.line(
            (shoulder, elbow, hand),
            fill=c["skin"],
            width=max(2, int(7 * s)),
            joint="curve"
        )

        d.ellipse(
            (
                hand[0] - 5 * s,
                hand[1] - 5 * s,
                hand[0] + 5 * s,
                hand[1] + 5 * s
            ),
            fill=c["skin"],
            outline=(35, 35, 42),
            width=max(1, int(s))
        )

    hy = ground - 180 * s + bob

    d.ellipse(
        (
            cx - 26 * s,
            hy - 27 * s,
            cx + 26 * s,
            hy + 28 * s
        ),
        fill=c["skin"],
        outline=(35, 35, 42),
        width=max(2, int(2 * s))
    )

    d.pieslice(
        (
            cx - 27 * s,
            hy - 31 * s,
            cx + 27 * s,
            hy + 18 * s
        ),
        180,
        360,
        fill=c["hair"],
        outline=(35, 35, 42)
    )

    eye_y = hy - 3 * s

    for ex in (-9, 9):

        d.ellipse(
            (
                cx + (ex - 2) * s,
                eye_y - 2 * s,
                cx + (ex + 2) * s,
                eye_y + 3 * s
            ),
            fill=(25, 25, 30)
        )

    if pose == "angry":

        d.line(
            (cx - 17 * s, hy - 12 * s,
             cx - 5 * s, hy - 8 * s),
            fill=c["hair"],
            width=max(1, int(3 * s))
        )

        d.line(
            (cx + 5 * s, hy - 8 * s,
             cx + 17 * s, hy - 12 * s),
            fill=c["hair"],
            width=max(1, int(3 * s))
        )

    if pose == "surprise":

        d.ellipse(
            (
                cx - 4 * s,
                hy + 8 * s,
                cx + 4 * s,
                hy + 18 * s
            ),
            fill=(55, 35, 35)
        )

    elif pose == "laugh":

        d.arc(
            (
                cx - 9 * s,
                hy + 3 * s,
                cx + 9 * s,
                hy + 20 * s
            ),
            0,
            180,
            fill=(55, 30, 30),
            width=max(2, int(2 * s))
        )

    else:

        d.arc(
            (
                cx - 8 * s,
                hy + 6 * s,
                cx + 8 * s,
                hy + 17 * s
            ),
            10,
            170,
            fill=(55, 30, 30),
            width=max(1, int(2 * s))
        )

    d.ellipse(
        (
            cx + 13 * s,
            top + 19 * s,
            cx + 20 * s,
            top + 26 * s
        ),
        fill=c["accent"]
    )

    if label:

        box = d.textbbox((0, 0), label)

        tw = box[2] - box[0]

        d.rounded_rectangle(
            (
                cx - tw / 2 - 9 * s,
                hy - 55 * s,
                cx + tw / 2 + 9 * s,
                hy - 35 * s
            ),
            radius=max(1, int(6 * s)),
            fill=(18, 25, 38)
        )

        d.text(
            (cx - tw / 2, hy - 53 * s),
            label,
            fill="white"
        )
