import math
from PIL import ImageDraw


class Stickman:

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

    def draw(
        self,
        draw,
        x,
        y,
        pose="standing",
        frame=0,
        expression=None
    ):

        color = self.color
        s = self.size

        line_width = max(3, int(7 * s))

        # Animation movement
        movement = math.sin(frame * 0.25)

        # Head
        radius = int(30 * s)

        head_x = x
        head_y = y

        draw.ellipse(
            (
                head_x - radius,
                head_y - radius,
                head_x + radius,
                head_y + radius
            ),
            outline=color,
            width=line_width
        )

        # Face expression
        face = expression or self.expression

        eye_y = head_y - 5 * s

        if face == "happy":

            draw.ellipse(
                (x - 13*s, eye_y - 5*s,
                 x - 8*s, eye_y),
                fill=color
            )

            draw.ellipse(
                (x + 8*s, eye_y - 5*s,
                 x + 13*s, eye_y),
                fill=color
            )

            draw.arc(
                (x - 13*s, y + 2*s,
                 x + 13*s, y + 20*s),
                0, 180,
                fill=color,
                width=line_width
            )

        elif face == "sad":

            draw.ellipse(
                (x - 13*s, eye_y,
                 x - 8*s, eye_y + 5*s),
                fill=color
            )

            draw.ellipse(
                (x + 8*s, eye_y,
                 x + 13*s, eye_y + 5*s),
                fill=color
            )

            draw.arc(
                (x - 13*s, y + 10*s,
                 x + 13*s, y + 27*s),
                180, 360,
                fill=color,
                width=line_width
            )

        elif face == "surprised":

            draw.ellipse(
                (x - 14*s, eye_y - 5*s,
                 x - 7*s, eye_y + 5*s),
                fill=color
            )

            draw.ellipse(
                (x + 7*s, eye_y - 5*s,
                 x + 14*s, eye_y + 5*s),
                fill=color
            )

            draw.ellipse(
                (x - 5*s, y + 7*s,
                 x + 5*s, y + 19*s),
                outline=color,
                width=max(2, line_width - 2)
            )

        else:

            draw.ellipse(
                (x - 12*s, eye_y,
                 x - 7*s, eye_y + 5*s),
                fill=color
            )

            draw.ellipse(
                (x + 7*s, eye_y,
                 x + 12*s, eye_y + 5*s),
                fill=color
            )

            draw.line(
                (x - 8*s, y + 15*s,
                 x + 8*s, y + 15*s),
                fill=color,
                width=max(2, line_width - 2)
            )

        # Body
        body_top = y + radius
        body_length = 95 * s
        body_bottom = body_top + body_length

        draw.line(
            (x, body_top, x, body_bottom),
            fill=color,
            width=line_width
        )

        # Default arm movement
        arm_motion = movement * 25 * s

        if pose == "walking":

            left_arm = (x - 55*s + arm_motion,
                        body_top + 55*s)

            right_arm = (x + 55*s - arm_motion,
                         body_top + 55*s)

            left_leg = (x - 45*s + arm_motion,
                        body_bottom + 70*s)

            right_leg = (x + 45*s - arm_motion,
                         body_bottom + 70*s)

        elif pose == "running":

            left_arm = (x - 65*s + arm_motion,
                        body_top + 15*s)

            right_arm = (x + 65*s - arm_motion,
                         body_top + 80*s)

            left_leg = (x - 65*s + arm_motion,
                        body_bottom + 60*s)

            right_leg = (x + 65*s - arm_motion,
                         body_bottom + 60*s)

        elif pose == "waving":

            left_arm = (x - 55*s,
                        body_top + 65*s)

            right_arm = (x + 50*s,
                         body_top - 55*s)

            left_leg = (x - 35*s,
                        body_bottom + 70*s)

            right_leg = (x + 35*s,
                         body_bottom + 70*s)

        elif pose == "sitting":

            left_arm = (x - 55*s,
                        body_top + 55*s)

            right_arm = (x + 55*s,
                         body_top + 55*s)

            left_leg = (x - 65*s,
                        body_bottom + 40*s)

            right_leg = (x + 65*s,
                         body_bottom + 40*s)

        else:

            left_arm = (x - 55*s,
                        body_top + 65*s)

            right_arm = (x + 55*s,
                         body_top + 65*s)

            left_leg = (x - 35*s,
                        body_bottom + 85*s)

            right_leg = (x + 35*s,
                         body_bottom + 85*s)

        # Arms
        draw.line(
            (x, body_top + 15*s, *left_arm),
            fill=color,
            width=line_width
        )

        draw.line(
            (x, body_top + 15*s, *right_arm),
            fill=color,
            width=line_width
        )

        # Legs
        draw.line(
            (x, body_bottom, *left_leg),
            fill=color,
            width=line_width
        )

        draw.line(
            (x, body_bottom, *right_leg),
            fill=color,
            width=line_width
        )
