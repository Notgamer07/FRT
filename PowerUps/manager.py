import random
import pygame
from collections import deque

from .registry import POWERUPS
from .pickup import PowerUpPickup

class PowerUpManager:
    MAX_INVENTORY = 3
    def __init__(self):

        self.inventory = deque()
        self.activatePowerup = None 
        self.pickups = pygame.sprite.Group()

    def collect(self, powerup):
        if len(self.inventory) < self.MAX_INVENTORY:
            self.inventory.append(powerup.powerup_cls)

    def spawn(self,x):
        powerup_cls = random.choice(POWERUPS)
        pickup = PowerUpPickup(powerup_cls,x)
        self.pickups.add(pickup)

    def use_next(self, game):

        if self.activatePowerup is not None: # if any power is activated, return false
            return False

        if not self.inventory: # if there is no power in the inventory, return false
            return False
        powerup_cls = self.inventory[0]
        powerup = powerup_cls()
        powerup.activate(game)
        self.inventory[0] = powerup
        if not powerup.finished():
            self.activatePowerup = powerup
        else:
            self.inventory.popleft()
        return True
    
    def update(self, game, dt):
        if self.activatePowerup is None:
            return
        self.activatePowerup.update(game,dt)
        if self.activatePowerup.finished():
            self.activatePowerup.deactivate(game)
            self.inventory.popleft()
            self.activatePowerup = None
    
    def check_collision(self,player):
        for pickup in self.pickups:
            if player.colliderect(pickup.rect):
                return pickup

        return None
