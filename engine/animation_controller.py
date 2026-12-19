from character import Character, CharacterStyle
from animation import Animator


class CharacterController:

    VALID_STATES = [
        "idle",
        "walk",
        "wave",
        "point",
        "think",
        "sad",
        "angry",
        "surprised",
        "laugh"
    ]

    def __init__(
        self,
        name="Character",
        style=None,
        scale=1.0,
        x=0,
        y=0,
        facing=1
    ):

        self.character = Character(
            name,
            style or CharacterStyle(),
            scale
        )

        self.animator = Animator()

        self.x = x
        self.y = y

        self.facing = facing

        self.talking = False

        self.visible = True

    def play(self, state, talking=None):

        if state not in self.VALID_STATES:

            raise ValueError(
                f"Invalid animation: {state}"
            )

        self.animator.set_state(state)

        if talking is not None:

            self.talking = talking

    def set_position(self, x, y):

        self.x = x
        self.y = y

    def look_at(self, target_x):

        self.facing = 1 if target_x >= self.x else -1

    def tick_and_draw(self, image, dt):

        if not self.visible:
            return

        pose, expression, blink, mouth = (
            self.animator.update(
                dt,
                self.talking
            )
        )

        self.character.draw(
            image,
            self.x,
            self.y,
            pose,
            expression,
            self.facing,
            blink,
            mouth
        )
