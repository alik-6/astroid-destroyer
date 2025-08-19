import sys
from asteroid import Asteroid
from asteroidfield import AsteroidField
import pygame
from constants import *
from player import Player
from shot import Shot
def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    clock = pygame.time.Clock()
    dt = 0.0
    running = True
    updatable, drawable, asteroids = pygame.sprite.Group(), pygame.sprite.Group(), pygame.sprite.Group()
    shot_group = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Player.containers = (updatable, drawable)
    Shot.containers = (updatable, drawable, shot_group)
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField() 
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.check_collision(player):
                print("Game Over!")
                sys.exit()
            for shot in shot_group:
                if shot.check_collision(asteroid):
                    shot.kill()
                    asteroid.kill()
        screen.fill((0, 0, 0)) 
        for draw in drawable:
            draw.draw(screen)


        pygame.display.flip()

        dt = clock.tick(60.0) / 1000
    pygame.quit()

if __name__ == "__main__":
    main()

