from .powerup import PowerUp
from pygame import image

class InvisibilityPowerUp(PowerUp):
    NAME = "Invisibility"
    ICON = image.load("assets/powerups/invisibility.png")
    DURATION = 5
    image_path = ["assets/powerups/invisibility_0.png","assets/powerups/invisibility_1.png"]

    def __init__(self):
        super().__init__()
        self.time_left = self.DURATION
        for file in self.image_path:
            img = image.load(file).convert_alpha().set_colorkey((0,0,0))
            self.activatedIMG.append(img)

    def activate(self, game):
        game.player.invisible = True
        self.activatedIMG = 0
        self.rect = self.IMAGES[self.activatedIMG].get_rect()
        self.rect.topleft = (5,50)
        

    def update(self, game, dt):
        self.time_left -= dt
        


    def deactivate(self, game):
        game.player.invisible = False

    def finished(self):
        return self.time_left <= 0