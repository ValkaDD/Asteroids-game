import pygame
from constants import *
import math

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        pygame.draw.polygon(screen,"white",self.triangle(),LINE_WIDTH)
        
    def update(self, dt):
        # must override
        pass
    def collides_with(self,other):
        distance = math.sqrt((other.position.x - self.position.x) ** 2 + ( other.position.y - self.position.y) ** 2)
        combined_radius = self.radius + other.radius
        if distance < combined_radius:
            return True
        return False
