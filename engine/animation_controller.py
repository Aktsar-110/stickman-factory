
import math


class AnimationController:

    def __init__(self, fps=24):
        self.fps = fps
        self.current_action = "idle"
        self.previous_action = "idle"
        self.action_start = 0
        self.transition_duration = 12

    def set_action(self, action, frame):

        if action != self.current_action:
            self.previous_action = self.current_action
            self.current_action = action
            self.action_start = frame

    def get_state(self, frame):

        t = frame / self.fps

        elapsed = frame - self.action_start

        transition = min(
            1.0,
            elapsed / self.transition_duration
        )

        state = {
            "action": self.current_action,
            "time": t,
            "elapsed": elapsed,
            "transition": transition,
            "body_bounce": 0.0,
            "head_rotation": 0.0,
            "arm_swing": 0.0,
            "leg_swing": 0.0,
            "body_lean": 0.0,
            "mouth_open": 0.0,
        }

        phase = t * 2 * math.pi

        action = self.current_action

        if action == "idle":

            state["body_bounce"] = math.sin(phase * 0.5) * 2
            state["head_rotation"] = math.sin(phase * 0.3) * 2

        elif action == "walking":

            state["body_bounce"] = abs(math.sin(phase * 2)) * 4
            state["arm_swing"] = math.sin(phase * 2) * 24
            state["leg_swing"] = math.sin(phase * 2) * 30

        elif action == "running":

            state["body_bounce"] = abs(math.sin(phase * 3)) * 9
            state["arm_swing"] = math.sin(phase * 3) * 38
            state["leg_swing"] = math.sin(phase * 3) * 45
            state["body_lean"] = 12

        elif action == "talking":

            state["body_bounce"] = math.sin(phase * 1.5) * 1.5
            state["head_rotation"] = math.sin(phase) * 3
            state["mouth_open"] = (
                0.5 + 0.5 * math.sin(phase * 4)
            )

        elif action == "waving":

            state["arm_swing"] = math.sin(phase * 3) * 35
            state["body_bounce"] = math.sin(phase * 2) * 2

        elif action == "jumping":

            state["body_bounce"] = abs(
                math.sin(elapsed / self.fps * math.pi * 2)
            ) * 65

            state["leg_swing"] = math.sin(phase) * 15

        elif action == "thinking":

            state["head_rotation"] = -8
            state["body_bounce"] = math.sin(phase * 0.5)

        elif action == "laughing":

            state["body_bounce"] = abs(math.sin(phase * 5)) * 7
            state["head_rotation"] = math.sin(phase * 4) * 5
            state["mouth_open"] = 1.0

        elif action == "surprised":

            state["body_bounce"] = (
                -12 if elapsed < 5 else 0
            )

            state["head_rotation"] = 0
            state["mouth_open"] = 1.0

        elif action == "dancing":

            state["body_bounce"] = abs(math.sin(phase * 2)) * 12
            state["arm_swing"] = math.sin(phase * 2) * 45
            state["leg_swing"] = math.sin(phase * 2) * 35
            state["body_lean"] = math.sin(phase) * 12

        return state
