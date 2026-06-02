import pygame

class PowerUpPickup(pygame.sprite.Sprite):
    def __init__(self, powerup_cls, x):
        super().__init__()
        self.powerup_cls = powerup_cls
        self.image = powerup_cls.ICON
        self.rect = self.image.get_frect(topleft = (x,-50))

    def update(self, dt,speed, height):
        if self.rect.top > height:
            self.kill()
        else :
            self.rect.y += speed * dt 
