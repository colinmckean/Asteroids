import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
import player
import asteroid
import shot
from asteroidfield import AsteroidField

# or import everything: from module_name import *
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    shot.Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)
    player1 = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        log_state()
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)
        for asteroid_obj in asteroids:
            if asteroid_obj.collides_with(player1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for asteroid_obj in list(asteroids):
            for shot_obj in list(shots):
                if asteroid_obj.collides_with(shot_obj):
                    log_event("asteroid_shot")
                    shot_obj.kill()
                    asteroid_obj.split()
                    break

        screen.fill((0, 0, 0))
        for draw in drawable:
            draw.draw(screen)
        pygame.display.flip()
if __name__ == "__main__":
    main()
