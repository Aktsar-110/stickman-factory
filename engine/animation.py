import math


class Animator:

    def __init__(self):

        self.state = "idle"
        self.state_time = 0

        self.blink_clock = 0

    def set_state(self, state):

        if state != self.state:

            self.state = state
            self.state_time = 0

    def update(self, dt, talking=False):

        dt = max(0, min(dt, 0.1))

        self.state_time += dt
        self.blink_clock += dt

        t = self.state_time

        pose = {
            "arm_l": 0,
            "arm_r": 0,
            "leg_l": 0,
            "leg_r": 0,
            "body_lean": 0,
            "head_tilt": 0,
            "bob": 0
        }

        expression = "neutral"

        # Eye blinking
        cycle = self.blink_clock % 3.2

        blink = max(
            0,
            1 - abs(cycle - 3.08) / 0.10
        ) if cycle > 2.98 else 0

        # Idle
        if self.state == "idle":

            pose["bob"] = math.sin(t*2) * 1.2

            pose["arm_l"] = math.sin(t*1.3)*2
            pose["arm_r"] = math.sin(t*1.1)*2

        # Walking
        elif self.state == "walk":

            w = math.sin(t*8.5)

            pose["leg_l"] = w*17
            pose["leg_r"] = -w*17

            pose["arm_l"] = -w*13
            pose["arm_r"] = w*13

            pose["bob"] = abs(w)*3

        # Waving
        elif self.state == "wave":

            pose["arm_r"] = 30 + math.sin(t*7)*7

            expression = "happy"

        # Pointing
        elif self.state == "point":

            pose["arm_r"] = 48

        # Thinking
        elif self.state == "think":

            pose["arm_r"] = 24
            pose["head_tilt"] = -5

            expression = "thinking"

        # Sad
        elif self.state == "sad":

            pose["body_lean"] = -2
            pose["head_tilt"] = 5

            expression = "sad"

        # Angry
        elif self.state == "angry":

            pose["arm_l"] = -10
            pose["arm_r"] = 10

            expression = "angry"

        # Surprised
        elif self.state == "surprised":

            pose["arm_l"] = -16
            pose["arm_r"] = 16

            expression = "surprised"

        # Laugh
        elif self.state == "laugh":

            pose["bob"] = abs(math.sin(t*9))*4

            pose["head_tilt"] = math.sin(t*5)*4

            expression = "happy"

        # Talking
        mouth = 0.1

        if talking:

            mouth = 0.25 + 0.65 * (
                0.5 + 0.5*math.sin(t*17)
            )

        return pose, expression, blink, mouth
from pathlib import Path
from PIL import Image


def generate_frames(idea):

    WIDTH = 720
    HEIGHT = 1280

    FPS = 24
    DURATION = 5

    TOTAL_FRAMES = FPS * DURATION

    output_dir = Path("output/frames")
    output_dir.mkdir(parents=True, exist_ok=True)

    for frame_number in range(TOTAL_FRAMES):

        frame = Image.new(
            "RGB",
            (WIDTH, HEIGHT),
            (240, 240, 240)
        )

        create_scene(frame, idea)

        frame_path = output_dir / f"{frame_number:04d}.png"

        frame.save(frame_path)

    print(f"Generated {TOTAL_FRAMES} frames successfully.")

    return output_dir
