import pygame
from sys import exit

width = 800
height = 400

# ALWAYS FIRST
pygame.init()

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Runner")

clock = pygame.time.Clock()

# Surfaces
# orange = pygame.image.load("orange.png")

sky_surface = pygame.image.load("src/graphics/Sky.png")
ground_surface = pygame.image.load("src/graphics/ground.png")

while True:
    # Check Input (Event Loop)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

            # Force quits code
            exit("Game Closed")

    # Draw Elements

    # Attack Surfaces to the Disp. Surface
    screen.blit(sky_surface, (0, 0))
    screen.blit(ground_surface, (0, 300))


    # Update Everything
    pygame.display.update()

    # Cap Framerate
    clock.tick(60)