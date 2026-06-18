from abc import ABC, abstractmethod
from os.path import dirname
class PowerUp(ABC):

    NAME = "Unknown"
    ICON = None
    IMG = None #adding this attribute so that non-instaneous powers can have activation images. and this will be used to draw the power
    TIMER = 0.2
    image_path : list

    def __init__(self):
        self.BASE_DIR = dirname(dirname(__file__))
        self.active = False

    @abstractmethod
    def activate(self, game):
        pass

    def update(self, game, dt):
        pass
    
    def _change_image(self):
        self.activateIMG = (self.activateIMG + 1) % self.totalIMG
        self.IMG = self.IMAGES[self.activateIMG]

    def deactivate(self, game):
        pass

    def finished(self):
        return True