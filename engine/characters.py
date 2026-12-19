import math
from PIL import ImageDraw


class CharacterStyle:

    def __init__(
        self,
        skin=(244, 190, 151),
        hair=(43, 37, 42),
        shirt=(55, 105, 166),
        pants=(48, 52, 68),
        shoes=(35, 32, 38),
        outline=(35, 34, 43)
    ):
        self.skin = skin
        self.hair = hair
        self.shirt = shirt
        self.pants = pants
        self.shoes = shoes
        self.outline = outline


class Character:

    def __init__(self, name="Character", style=None, scale=1.0):

        self.name = name
        self.style = style or CharacterStyle()
        self.scale = scale

    def draw(
        self,
        image,
        x,
        y,
        pose=None,
        expression="neutral",
        facing=1,
        blink=0,
        mouth=0.1
    ):

        d = ImageDraw.Draw(image)
        s = self.scale
        st = self.style

        pose = pose or {}

        def point(px, py):
            return (
                int(x + px * s * facing),
                int(y + py * s)
            )

        def ellipse(box, color, outline=None, width=2):

            p1 = point(box[0], box[1])
            p2 = point(box[2], box[3])

            coords = (
                min(p1[0], p2[0]),
                min(p1[1], p2[1]),
                max(p1[0], p2[0]),
                max(p1[1], p2[1])
            )

            d.ellipse(
                coords,
                fill=color,
                outline=outline,
                width=max(1, int(width * s))
            )

        def line(points, color, width):

            pts = [point(a, b) for a, b in points]

            d.line(
                pts,
                fill=color,
                width=max(1, int(width * s)),
                joint="curve"
            )

            r = max(1, int(width * s / 2))

            for px, py in pts:
                d.ellipse(
                    (px-r, py-r, px+r, py+r),
                    fill=color
                )

        def polygon(points, color):

            pts = [point(a, b) for a, b in points]

            d.polygon(
                pts,
                fill=color
            )

            d.line(
                pts + [pts[0]],
                fill=st.outline,
                width=max(1, int(2*s)),
                joint="curve"
            )

        bob = pose.get("bob", 0)
        lean = pose.get("body_lean", 0)

        # Shadow
        ellipse(
            (-40, -5, 40, 5),
            (205, 210, 215)
        )

        # Legs
        for side, key in [
            (-1, "leg_l"),
            (1, "leg_r")
        ]:

            swing = pose.get(key, 0)

            hip = (
                side * 10 + lean,
                -77 + bob
            )

            knee = (
                side * 10 + swing * 0.5,
                -39 + bob
            )

            ankle = (
                side * 10 + swing,
                -7
            )

            line(
                [hip, knee, ankle],
                st.outline,
                14
            )

            line(
                [hip, knee, ankle],
                st.pants,
                10
            )

            ellipse(
                (
                    ankle[0] + 2,
                    ankle[1] - 7,
                    ankle[0] + 23,
                    ankle[1] + 3
                ),
                st.shoes,
                st.outline
            )

        # Body
        polygon([
            (-18 + lean, -137 + bob),
            (18 + lean, -137 + bob),
            (23 + lean, -84 + bob),
            (13 + lean, -73 + bob),
            (-13 + lean, -73 + bob),
            (-23 + lean, -84 + bob)
        ], st.shirt)

        # Neck
        ellipse(
            (-7, -148 + bob, 7, -132 + bob),
            st.skin,
            st.outline
        )

        # Arms
        for side, key in [
            (-1, "arm_l"),
            (1, "arm_r")
        ]:

            swing = pose.get(key, 0)

            shoulder = (
                side * 17 + lean,
                -126 + bob
            )

            elbow = (
                side * 29 + swing * 0.45,
                -103 + swing * 0.18 + bob
            )

            hand = (
                side * 32 + swing,
                -82 + swing * 0.45 + bob
            )

            line(
                [shoulder, elbow, hand],
                st.outline,
                12
            )

            line(
                [shoulder, elbow, hand],
                st.skin,
                8
            )

            ellipse(
                (
                    hand[0]-5,
                    hand[1]-5,
                    hand[0]+5,
                    hand[1]+5
                ),
                st.skin,
                st.outline
            )

        # Head
        head_tilt = pose.get("head_tilt", 0)

        hx = head_tilt * 0.2

        ellipse(
            (hx-22, -190+bob, hx+22, -143+bob),
            st.skin,
            st.outline,
            3
        )

        # Hair
        ellipse(
            (hx-23, -194+bob, hx+23, -168+bob),
            st.hair,
            st.outline,
            2
        )

        polygon([
            (hx-22, -178+bob),
            (hx-12, -185+bob),
            (hx-5, -176+bob),
            (hx+4, -187+bob),
            (hx+12, -177+bob),
            (hx+21, -181+bob),
            (hx+19, -169+bob),
            (hx-20, -169+bob)
        ], st.hair)

        # Eyes
        eye_y = -169 + bob

        for ex in [-9, 8]:

            if blink > 0.5:

                line(
                    [
                        (hx+ex-3, eye_y),
                        (hx+ex+3, eye_y)
                    ],
                    st.outline,
                    2
                )

            else:

                ellipse(
                    (
                        hx+ex-3,
                        eye_y-3,
                        hx+ex+3,
                        eye_y+4
                    ),
                    (255, 255, 255),
                    st.outline,
                    1
                )

                ellipse(
                    (
                        hx+ex-1,
                        eye_y-1,
                        hx+ex+2,
                        eye_y+3
                    ),
                    (30, 30, 35)
                )

        # Eyebrows
        brow = {
            "neutral": 0,
            "happy": 0,
            "sad": 3,
            "angry": -3,
            "surprised": -4,
            "thinking": -2
        }.get(expression, 0)

        for ex in [-9, 8]:

            line(
                [
                    (hx+ex-4, eye_y-7+brow),
                    (hx+ex+3, eye_y-8)
                ],
                st.hair,
                2
            )

        # Nose
        line(
            [
                (hx+1, -164+bob),
                (hx+4, -160+bob)
            ],
            (196, 130, 105),
            2
        )

        # Mouth
        my = -153 + bob

        if expression == "happy":

            p1 = point(hx-7, my-5)
            p2 = point(hx+7, my+6)

            d.arc(
                (
                    min(p1[0], p2[0]),
                    min(p1[1], p2[1]),
                    max(p1[0], p2[0]),
                    max(p1[1], p2[1])
                ),
                5,
                175,
                fill=st.outline,
                width=max(1, int(2*s))
            )

        elif expression == "sad":

            p1 = point(hx-7, my-1)
            p2 = point(hx+7, my+8)

            d.arc(
                (
                    min(p1[0], p2[0]),
                    min(p1[1], p2[1]),
                    max(p1[0], p2[0]),
                    max(p1[1], p2[1])
                ),
                185,
                355,
                fill=st.outline,
                width=max(1, int(2*s))
            )

        elif expression == "surprised":

            ellipse(
                (hx-4, my-5, hx+4, my+7),
                st.outline
            )

        else:

            h = 2 + mouth * 7

            ellipse(
                (
                    hx-6,
                    my-2,
                    hx+6,
                    my+h
                ),
                st.outline
            )
