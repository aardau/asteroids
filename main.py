import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    
    # set GUI window & print starting messages
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    # initialize a clock for FPS calculations
    clock = pygame.time.Clock()
    dt = 0.0

    # create groups and containers for game objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    # before starting main game loop, create Player at center of the screen
    player_obj = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_obj = AsteroidField()

    # main game loop
    while True:
        # start logs
        log_state()

        # exit game loop if user closes window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # create background for game
        pygame.Surface.fill(screen, "black")

        # update updatable entities
        updatable.update(dt)

        # check for asteroid collisions w/ player
        for asteroid in asteroids:
            if asteroid.collides_with(player_obj):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # check for asteroid collisions w/ shot
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        # draw sprites on the screen every frame
        for sprite in drawable:
            sprite.draw(screen)

        # refresh the screen
        pygame.display.flip()

        # limit framerate to 60fps
        dt = clock.tick(60) / 1000 # call at end

if __name__ == "__main__":
    main()
