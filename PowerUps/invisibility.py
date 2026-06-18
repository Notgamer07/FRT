from .powerup import PowerUp
from pygame import image
from os.path import join
class InvisibilityPowerUp(PowerUp):
    NAME = "Invisibility"
    ICON = image.load("assets/powerups/invisibility.png")
    DURATION = 5
    image_path = ["assets/powerups/invisibility_0.png","assets/powerups/invisibility_1.png"]
    IMG = ICON

    def __init__(self):
        super().__init__()
        self.IMAGES = []
        self.time_left = self.DURATION
        self.activateIMG = -1 # init at -1 cause first use adds 1 resulting at [0] indexs
        self.totalIMG = len(self.image_path)
        for file in self.image_path:
            img = image.load(join(self.BASE_DIR,file))
            self.IMAGES.append(img)
        

    def activate(self, game):
        game.invisible = True
        self.activateIMG = (self.activateIMG  + 1 ) % self.totalIMG
        self.rect = self.IMAGES[self.activateIMG].get_rect()
        self.rect.topleft = (5,50)
        self.IMG = self.IMAGES[self.activateIMG]
        self.currTimer = self.TIMER # init with timer so that 1st update call changes img cuz idk what will happen otherwise.

    def update(self, game, dt):
        self.time_left -= dt
        self.currTimer += dt
        if self.currTimer >= self.TIMER:
            self.currTimer = 0
            self._change_image()

    def deactivate(self, game):
        game.invisible = False
        self.IMG = self.ICON

    def finished(self):
        return self.time_left <= 0