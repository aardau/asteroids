import pygame
from constants import *
from logger import log_state
from player import Player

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

    # create two main groups for game objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # set both groups as containers for the Player
    Player.containers = (updatable, drawable)

    # before starting main game loop, create Player at center of the screen
    player_var = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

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

        # update player movement every frame
        updatable.update(dt)

        # draw sprites on the screen every frame
        for sprite in drawable:
            sprite.draw(screen)

        # refresh the screen
        pygame.display.flip()

        # limit framerate to 60fps
        dt = clock.tick(60) / 1000 # call at end

if __name__ == "__main__":
    main()
