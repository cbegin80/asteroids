import circleshape
import pygame
from constants import LINE_WIDTH

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

        self.color = "white"
        self.line_width = LINE_WIDTH

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.position.x, self.position.y), self.radius, self.line_width)

    def update(self, dt):
        self.position += (self.velocity * dt)