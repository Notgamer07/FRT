from .powerup import PowerUp
from pygame import image

class HeartPowerUp(PowerUp):

    NAME = "Heart"
    ICON = image.load("assets/powerups/heart.png")
    IMG = ICON

    def activate(self, game):
        if game.lifes < 3:
            game.lifes += 1
    
    def finished(self):
        return True