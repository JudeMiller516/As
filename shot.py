import pygame
from circleshape import CircleShape
from constants import *

class Shot(CircleShape):
    def __init__(self, x, y, radius, velocity):
        super().__init__(x,y,SHOT_RADIUS)
        self.velocity = velocity
    def update(self, dt):
        super().update(dt)
        self.position += (self.velocity * dt)
    def draw(self,screen):
        pygame.draw.circle(screen,"white", (int(self.position.x), int(self.position.y)),int(self.radius))