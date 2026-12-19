ملف: engine/characters.py

```python
import math
from PIL import ImageDraw


class Stickman:

    SKIN = (255, 207, 166)
    SKIN_SHADOW = (224, 155, 119)
    HAIR = (48, 38, 42)
    OUTLINE = (42, 43, 55)
    WHITE = (255, 255, 255)

    def __init__(
        self,
        name="Character",
        color=(20, 20, 20),
        size=1.0,
        expression="normal"
    ):
        self.name = name
        self.color = color
        self.size = size
        self.expression = expression

        # Individual character identity
        if name.lower() == "hero":
            self.outfit = (39, 105, 155)
            self.outfit_light = (66, 145, 195)
            self.outfit_dark = (25, 69, 110)
            self.hair_style = "short"

        elif name.lower() == "friend":
            self.outfit = (220, 105, 75)
            self.outfit_light = (245, 145, 105)
            self.outfit_dark = (160, 65, 55)
            self.hair_style = "spiky"

        else:
            self.outfit = color
            self.outfit_light = tuple(
                min(255, c + 35) for c in color
            )
            self.outfit_dark = tuple(
                max(0, c - 35) for c in color
            )
            self.hair_style = "short"

    def _line(self, draw, points, color, width):
        points = [
            (int(x), int(y))
            for x, y in points
        ]

        draw.line(
            points,
            fill=color,
            width=max(1, int(width)),
            joint="curve"
        )

    def _joint(self, draw, x, y, radius, color):
        draw.ellipse(
            (
                int(x-radius),
                int(y-radius),
                int(x+radius),
                int(y+radius)
            ),
            fill=color
        )

    def _rounded(self, draw, box, radius, fill, outline=None, width=1):
        draw.rounded_rectangle(
            tuple(int(v) for v in box),
            radius=int(radius),
            fill=fill,
            outline=outline,
            width=max(1, int(width))
        )

    def _hair(self, draw, x, y, r, s):

        if self.hair_style == "spiky":

            points = [
                (x-r, y-8*s),
                (x-r+4*s, y-30*s),
                (x-r/2, y-20*s),
                (x-5*s, y-42*s),
                (x+8*s, y-20*s),
                (x+r/2, y-34*s),
                (x+r, y-8*s),
                (x+r, y+3*s),
                (x-r, y+3*s)
            ]

            draw.polygon(
                [(int(a), int(b)) for a, b in points],
                fill=self.HAIR
            )

        else:

            draw.pieslice(
                (
                    int(x-r),
                    int(y-r-5*s),
                    int(x+r),
                    int(y+r/2)
                ),
                180,
                360,
                fill=self.HAIR
            )

            draw.ellipse(
                (
                    int(x-r+4*s),
                    int(y-r+7*s),
                    int(x-r/2),
                    int(y-r/2+12*s)
                ),
                fill=self.HAIR
            )

    def _face(self, draw, x, y, r, s, face):

        eye_y = y - 1*s
        eye_spacing = 12*s

        # Ears
        for side in [-1, 1]:

            ex = x + side*r

            draw.ellipse(
                (
                    int(ex-7*s),
                    int(y-5*s),
                    int(ex+7*s),
                    int(y+13*s)
                ),
                fill=self.SKIN,
                outline=self.OUTLINE,
                width=max(1, int(2*s))
            )

        # Eye positions
        left_eye = x-eye_spacing
        right_eye = x+eye_spacing

        if face == "surprised":
            eye_h = 10*s
        elif face == "happy":
            eye_h = 3*s
        else:
            eye_h = 6*s

        for ex in [left_eye, right_eye]:

            if face == "happy":

                draw.arc(
                    (
                        int(ex-5*s),
                        int(eye_y-3*s),
                        int(ex+5*s),
                        int(eye_y+7*s)
                    ),
                    190,
                    350,
                    fill=self.OUTLINE,
                    width=max(2, int(3*s))
                )

            else:

                draw.ellipse(
                    (
                        int(ex-4*s),
                        int(eye_y-eye_h/2),
                        int(ex+4*s),
                        int(eye_y+eye_h/2)
                    ),
                    fill=self.OUTLINE
                )

                draw.ellipse(
                    (
                        int(ex-2*s),
                        int(eye_y-eye_h/2),
                        int(ex),
                        int(eye_y-eye_h/2+3*s)
                    ),
                    fill=self.WHITE
                )

        # Eyebrows
        brow_y = eye_y-11*s

        if face == "angry":

            self._line(
                draw,
                [
                    (left_eye-6*s, brow_y),
                    (left_eye+4*s, brow_y+4*s)
                ],
                self.HAIR,
                3*s
            )

            self._line(
                draw,
                [
                    (right_eye-4*s, brow_y+4*s),
                    (right_eye+6*s, brow_y)
                ],
                self.HAIR,
                3*s
            )

        elif face == "surprised":

            for ex in [left_eye, right_eye]:

                self._line(
                    draw,
                    [
                        (ex-5*s, brow_y),
                        (ex+5*s, brow_y)
                    ],
                    self.HAIR,
                    2*s
                )

        # Nose
        self._line(
            draw,
            [
                (x, y+3*s),
                (x+2*s, y+8*s)
            ],
            self.SKIN_SHADOW,
            2*s
        )

        # Mouth
        if face == "happy":

            draw.arc(
                (
                    int(x-12*s),
                    int(y+5*s),
                    int(x+12*s),
                    int(y+23*s)
                ),
                0,
                180,
                fill=(130, 55, 60),
                width=max(2, int(3*s))
            )

            draw.arc(
                (
                    int(x-9*s),
                    int(y+8*s),
                    int(x+9*s),
                    int(y+18*s)
                ),
                0,
                180,
                fill=(255, 255, 255),
                width=max(1, int(2*s))
            )

        elif face == "sad":

            draw.arc(
                (
                    int(x-10*s),
                    int(y+13*s),
                    int(x+10*s),
                    int(y+27*s)
                ),
                180,
                360,
                fill=(130, 55, 60),
                width=max(2, int(3*s))
            )

        elif face == "surprised":

            draw.ellipse(
                (
                    int(x-5*s),
                    int(y+8*s),
                    int(x+5*s),
                    int(y+21*s)
                ),
                fill=(115, 45, 55)
            )

        elif face == "angry":

            self._line(
                draw,
                [
                    (x-8*s, y+17*s),
                    (x+8*s, y+17*s)
                ],
                (120, 45, 50),
                3*s
            )

        else:

            self._line(
                draw,
                [
                    (x-7*s, y+16*s),
                    (x+7*s, y+16*s)
                ],
                (120, 65, 65),
                2*s
            )

        # Cheeks
        for side in [-1, 1]:

            cx = x + side*19*s

            draw.ellipse(
                (
                    int(cx-5*s),
                    int(y+8*s),
                    int(cx+5*s),
                    int(y+14*s)
                ),
                fill=(245, 155, 145)
            )

    def draw(
        self,
        draw,
        x,
        y,
        pose="standing",
        frame=0,
        expression=None
    ):

        s = self.size

        x = float(x)
        y = float(y)

        face = expression or self.expression

        # Animation
        t = frame / 24.0

        walking = pose in ("walking", "running")

        if walking:
            speed = 7 if pose == "running" else 4
            cycle = math.sin(t*speed)
        else:
            cycle = 0

        bounce = abs(math.sin(t*8))*3*s if walking else math.sin(t*2)*2*s

        y -= bounce

        # Proportions
        head_r = 38*s
        head_y = y

        neck_y = head_y + 33*s
        shoulder_y = head_y + 58*s
        waist_y = head_y + 139*s
        hip_y = waist_y + 4*s

        limb = 9*s

        # Shadow
        draw.ellipse(
            (
                int(x-46*s),
                int(y+263*s),
                int(x+46*s),
                int(y+276*s)
            ),
            fill=(95, 105, 110)
        )

        # Legs animation
        if pose == "walking":

            leg_a = cycle*25*s
            leg_b = -cycle*25*s

            knee_left = (x-17*s+leg_a*.4, waist_y+53*s)
            knee_right = (x+17*s+leg_b*.4, waist_y+53*s)

            foot_left = (x-27*s+leg_a, waist_y+104*s)
            foot_right = (x+27*s+leg_b, waist_y+104*s)

        elif pose == "running":

            leg_a = cycle*36*s
            leg_b = -cycle*36*s

            knee_left = (x-20*s+leg_a*.5, waist_y+40*s)
            knee_right = (x+20*s+leg_b*.5, waist_y+40*s)

            foot_left = (x-28*s+leg_a, waist_y+85*s)
            foot_right = (x+28*s+leg_b, waist_y+85*s)

        elif pose == "sitting":

            knee_left = (x-48*s, waist_y+45*s)
            knee_right = (x+48*s, waist_y+45*s)

            foot_left = (x-65*s, waist_y+47*s)
            foot_right = (x+65*s, waist_y+47*s)

        else:

            knee_left = (x-18*s, waist_y+55*s)
            knee_right = (x+18*s, waist_y+55*s)

            foot_left = (x-28*s, waist_y+112*s)
            foot_right = (x+28*s, waist_y+112*s)

        # Legs
        for hip, knee, foot in [
            ((x-15*s, hip_y), knee_left, foot_left),
            ((x+15*s, hip_y), knee_right, foot_right)
        ]:

            self._line(
                draw,
                [hip, knee, foot],
                self.OUTLINE,
                limb+3*s
            )

            self._line(
                draw,
                [hip, knee, foot],
                self.SKIN,
                limb
            )

            self._joint(
                draw,
                *knee,
                6*s,
                self.SKIN
            )

        # Shoes
        for foot, direction in [
            (foot_left, -1),
            (foot_right, 1)
        ]:

            fx, fy = foot

            self._rounded(
                draw,
                (
                    fx-15*s,
                    fy-7*s,
                    fx+19*s,
                    fy+9*s
                ),
                7*s,
                (38, 43, 55),
                self.OUTLINE,
                2*s
            )

            self._line(
                draw,
                [
                    (fx-10*s, fy+4*s),
                    (fx+13*s, fy+4*s)
                ],
                (235, 235, 240),
                2*s
            )

        # Arms
        if pose == "waving":

            left_hand = (x-57*s, shoulder_y+63*s)

            wave_angle = math.sin(t*7)*12*s

            right_hand = (
                x+75*s+wave_angle,
                shoulder_y-70*s
            )

            elbow_left = (x-47*s, shoulder_y+35*s)
            elbow_right = (x+48*s, shoulder_y-5*s)

        elif pose == "walking":

            arm_a = cycle*24*s

            left_hand = (x-65*s-arm_a, shoulder_y+45*s)
            right_hand = (x+65*s+arm_a, shoulder_y+45*s)

            elbow_left = (x-35*s-arm_a*.5, shoulder_y+22*s)
            elbow_right = (x+35*s+arm_a*.5, shoulder_y+22*s)

        elif pose == "running":

            left_hand = (x-68*s-cycle*25*s, shoulder_y+10*s)
            right_hand = (x+68*s+cycle*25*s, shoulder_y+80*s)

            elbow_left = (x-38*s, shoulder_y-5*s)
            elbow_right = (x+38*s, shoulder_y+50*s)

        else:

            left_hand = (x-65*s, shoulder_y+65*s)
            right_hand = (x+65*s, shoulder_y+65*s)

            elbow_left = (x-39*s, shoulder_y+32*s)
            elbow_right = (x+39*s, shoulder_y+32*s)

        # Arms with sleeves and forearms
        for shoulder, elbow, hand in [
            ((x-30*s, shoulder_y), elbow_left, left_hand),
            ((x+30*s, shoulder_y), elbow_right, right_hand)
        ]:

            self._line(
                draw,
                [shoulder, elbow],
                self.OUTLINE,
                17*s
            )

            self._line(
                draw,
                [shoulder, elbow],
                self.outfit,
                12*s
            )

            self._line(
                draw,
                [elbow, hand],
                self.OUTLINE,
                12*s
            )

            self._line(
                draw,
                [elbow, hand],
                self.SKIN,
                7*s
            )

            self._joint(
                draw,
                *elbow,
                7*s,
                self.SKIN
            )

            # Hands
            hx, hy = hand

            draw.ellipse(
                (
                    int(hx-7*s),
                    int(hy-7*s),
                    int(hx+7*s),
                    int(hy+7*s)
                ),
                fill=self.SKIN,
                outline=self.OUTLINE,
                width=max(1, int(2*s))
            )

        # Neck
        self._line(
            draw,
            [
                (x, neck_y),
                (x, shoulder_y+2*s)
            ],
            self.SKIN,
            15*s
        )

        # Torso
        torso_box = (
            x-34*s,
            shoulder_y-2*s,
            x+34*s,
            waist_y
        )

        self._rounded(
            draw,
            torso_box,
            19*s,
            self.OUTLINE
        )

        self._rounded(
            draw,
            (
                x-30*s,
                shoulder_y,
                x+30*s,
                waist_y-3*s
            ),
            16*s,
            self.outfit
        )

        # Shirt highlight
        draw.polygon(
            [
                (int(x-26*s), int(shoulder_y+5*s)),
                (int(x-8*s), int(shoulder_y+5*s)),
                (int(x-18*s), int(waist_y-8*s)),
                (int(x-28*s), int(waist_y-15*s))
            ],
            fill=self.outfit_light
        )

        # Collar
        draw.polygon(
            [
                (int(x-12*s), int(shoulder_y+1*s)),
                (int(x+12*s), int(shoulder_y+1*s)),
                (int(x), int(shoulder_y+19*s))
            ],
            fill=(245, 245, 245)
        )

        # Shirt emblem
        draw.ellipse(
            (
                int(x+9*s),
                int(shoulder_y+33*s),
                int(x+21*s),
                int(shoulder_y+45*s)
            ),
            fill=(255, 220, 120)
        )

        # Waist / belt
        self._rounded(
            draw,
            (
                x-29*s,
                waist_y-7*s,
                x+29*s,
                waist_y+5*s
            ),
            4*s,
            self.outfit_dark
        )

        # Head outline
        draw.ellipse(
            (
                int(x-head_r),
                int(head_y-head_r),
                int(x+head_r),
                int(head_y+head_r)
            ),
            fill=self.OUTLINE
        )

        # Face
        draw.ellipse(
            (
                int(x-head_r+3*s),
                int(head_y-head_r+3*s),
                int(x+head_r-3*s),
                int(head_y+head_r-3*s)
            ),
            fill=self.SKIN
        )

        # Hair
        self._hair(
            draw,
            x,
            head_y,
            head_r,
            s
        )

        # Face details
        self._face(
            draw,
            x,
            head_y,
            head_r,
            s,
            face
        )

        # Highlight on head
        draw.arc(
            (
                int(x-head_r+7*s),
                int(head_y-head_r+7*s),
                int(x+head_r-7*s),
                int(head_y+head_r-7*s)
            ),
            195,
            270,
            fill=(255, 235, 215),
            width=max(1, int(2*s))
        )
```
