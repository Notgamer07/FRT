from .powerup import PowerUp
from pygame import image

class OmniscientPowerUp(PowerUp):
    NAME = "Omniscient"
    ICON = image.load("assets/powerups/omniscient.png")
    DURATION = 400
    IMG = ICON # should start with ICON ONLY, the activation images will be changed when actiavted.

    def __init__(self):
        super().__init__()
        self.time_left = self.DURATION
        self.prevAns = None

    def activate(self, game):
        ans = game.ques.correct
        game.label.set_text(ans)

    def update(self, game, dt):
        self.time_left -= dt
        ans = game.ques.correct
        if ans != self.prevAns:
            game.label.set_text(ans)
            self.prevAns = ans
        if self.time_left <= 0:
            self.deactivate(game)

    def deactivate(self, game):
        self.prevAns = ""
        ques = game.ques.question
        game.label.set_text(ques)
        

    def finished(self):
        return self.time_left <= 0