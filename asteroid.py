import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = radius

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position,
                           self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        angle = random.uniform(20, 50)
        velocity_1 = self.velocity.rotate(angle)
        velocity_2 = self.velocity.rotate(-abs(angle))

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        velocity_multiplier = 1.2

        smaller_asteroid_1 = Asteroid(self.position, self.position, new_radius)
        smaller_asteroid_2 = Asteroid(self.position, self.position, new_radius)

        smaller_asteroid_1.velocity = velocity_1 * velocity_multiplier
        smaller_asteroid_2.velocity = velocity_2 * velocity_multiplier
