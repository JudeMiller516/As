import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    spaceRock = pygame.sprite.Group()
    shoot = pygame.sprite.Group()
    
    Player.containers = (updatable,drawable)
    Asteroid.containers = (spaceRock,updatable,drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shoot, drawable, updatable)
    
    character = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for shot in shoot:
            shot.draw(screen)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            character.shoot()
        for asteroids in spaceRock:
            for bullet in shoot:
                if bullet.collider(asteroids):
                    asteroids.split()
                    bullet.kill()

        updatable.update(dt)
        for asteroid in spaceRock:
            if character.collider(asteroid):
                print("Game over")
                sys.exit()
        for i in drawable:
            i.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000
        
    
        
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()