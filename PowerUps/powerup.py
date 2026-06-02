from abc import ABC, abstractmethod

class PowerUp(ABC):

    NAME = "Unknown"
    ICON = None

    def __init__(self):
        self.active = False

    @abstractmethod
    def activate(self, game):
        pass

    def update(self, game, dt):
        pass

    def deactivate(self, game):
        pass

    def finished(self):
        return True