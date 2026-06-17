from .powerup import PowerUp
from pygame import image
from os.path import dirname, join

BASE_DIR = dirname(dirname(__file__))

class InvisibilityPowerUp(PowerUp):
    NAME = "Invisibility"
    ICON = image.load(join(BASE_DIR,"assets/powerups/invisibility.png"))
    DURATION = 5
    image_path = ["assets/powerups/invisibility_0.png","assets/powerups/invisibility_1.png"]
    IMG = ICON

    def __init__(self):
        super().__init__()
        self.IMAGES = []
        self.time_left = self.DURATION
        self.activateIMG = -1
        self.totalIMG = len(self.image_path)
        for file in self.image_path:
            img = image.load(join(BASE_DIR,file))
            self.IMAGES.append(img)

    def activate(self, game):
        game.invisible = True
        self.activateIMG = (self.activateIMG  + 1 ) % self.totalIMG
        self.rect = self.IMAGES[self.activateIMG].get_rect()
        self.rect.topleft = (5,50)
        self.IMG = self.IMAGES[self.activateIMG]
        

    def update(self, game, dt):
        self.time_left -= dt
        self.activateIMG = (self.activateIMG  + 1 ) % self.totalIMG        
        self.rect = self.IMAGES[self.activateIMG].get_rect()
        self.rect.topleft = (5,50)
        self.IMG = self.IMAGES[self.activateIMG]

    def deactivate(self, game):
        game.invisible = False
        self.IMG = self.ICON

    def finished(self):
        return self.time_left <= 0