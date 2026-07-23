import sys

import pygame

import constants
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    print(f"Starting Asteroids! {pygame.version.ver}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)
    asteroid_field = AsteroidField()
    player1 = Player(
        constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2, constants.PLAYER_RADIUS
    )
    while True:
        log_state()
        clock = pygame.time.Clock()
        dt = 0.0
        dt = clock.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.quit:
                return
        screen.fill(color="black")
        updatable.update(dt)
        player1.cooldown_timer -= dt
        for ass in asteroids:
            if ass.collides_with(player1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:
                if ass.collides_with(shot):
                    log_event("asteroid_shot")
                    ass.split()
                    shot.kill()

        for draw in drawable:
            draw.draw(screen)
        pygame.display.flip()


if __name__ == "__main__":
    main()
