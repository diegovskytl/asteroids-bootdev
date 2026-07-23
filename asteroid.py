import random

import pygame

import constants
import logger
from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.SurfaceType) -> None:
        pygame.draw.circle(
            screen, "white", self.position, self.radius, constants.LINE_WIDTH
        )

    def update(self, dt: float):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            logger.log_event("asteroid_split")
            angle1 = random.uniform(20, 50)
            angle2 = random.uniform(20, 50)
            size = self.radius - constants.ASTEROID_MIN_RADIUS
            ast1 = Asteroid(self.position.x, self.position.y, size)
            ast2 = Asteroid(self.position.x, self.position.y, size)
            ast1.velocity = self.velocity * 1.2
            ast2.velocity = self.velocity * 1.2
            ast1.velocity = self.velocity.rotate(angle1)
            ast1.velocity = self.velocity.rotate(angle2)
