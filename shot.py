from circleshape import CircleShape
from constants import LINE_WIDTH, SHOT_RADIUS
import pygame


class Shot(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.__shot_radius = SHOT_RADIUS

    def draw(self, screen: pygame.SurfaceType) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float):
        self.position += self.velocity * dt
