from .powerup import PowerUp
from pygame import image
from os.path import join, dirname

BASE_DIR = dirname(dirname(__file__))

class OmniscientPowerUp(PowerUp):
    NAME = "Omniscient"
    ICON = image.load("assets/powerups/omniscient.png")
    DURATION = 10 # this power lats 5 seconds
    IMG = ICON # should start with ICON ONLY, the activation images will be changed when actiavted.
    image_path = ["assets/powerups/omniscient_2.png","assets/powerups/omniscient_1.png"]

    def __init__(self):
        super().__init__()
        self.IMAGES = []
        self.time_left = self.DURATION
        self.prevAns = None
        self.totalIMG = len(self.image_path)
        self.activateIMG = -1
        for file in self.image_path:
            img = image.load(join(self.BASE_DIR, file))
            self.IMAGES.append(img)

    def activate(self, game):
        ans = game.ques.correct
        game.label.set_text(ans)
        self.activateIMG = (self.activateIMG  + 1 ) % self.totalIMG
        self.rect = self.IMAGES[self.activateIMG].get_rect()
        self.rect.topleft = (5,50)
        self.IMG = self.IMAGES[self.activateIMG]
        self.currTimer = self.TIMER

    def update(self, game, dt):
        self.time_left -= dt
        ans = game.ques.correct
        self.currTimer += dt
        if ans != self.prevAns:
            game.label.set_text(ans)
            self.prevAns = ans
        if self.time_left <= 0:
            self.deactivate(game)
        if self.currTimer >= self.TIMER:
            self.currTimer = 0
            self._change_image()

    def deactivate(self, game):
        self.prevAns = ""
        ques = game.ques.question
        game.label.set_text(ques)
        

    def finished(self):
        return self.time_left <= 0