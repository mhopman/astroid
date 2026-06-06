import sys
import pygame
import constants
import player
import asteroid
import asteroidfield
import shot
from logger import log_state, log_event

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    # initiate game
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    x1 = constants.SCREEN_WIDTH / 2
    y1 = constants.SCREEN_HEIGHT / 2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    shot.Shot.containers = (shots, updatable, drawable)
    player_1 = player.Player(x1, y1)
    asteroidfield_1  =  asteroidfield.AsteroidField()
    dt = 0.0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = game_clock.tick(60) / 1000
        # print(f"dt : {dt}")
        screen.fill("black")
        updatable.update(dt)
        for astr in asteroids:
            if astr.collides_with(player_1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for astr in asteroids:
            for sht in shots:
                if astr.collides_with(sht):
                    log_event("asteroid_shot")
                    astr.split()
                    sht.kill()
        for obj in drawable:
            obj.draw(screen)
        # player_1.draw(screen)
        pygame.display.flip()  


if __name__ == "__main__":
    main()
