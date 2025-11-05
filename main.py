import pygame
from sys import exit

width = 800
height = 400

# ALWAYS FIRST
pygame.init()

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Runner")

clock = pygame.time.Clock()

font = pygame.font.Font("src/font/Pixeltype.ttf", 50)

game_active = True

# Surfaces
orange = pygame.image.load("orange.png")

sky_surface = pygame.image.load("src/graphics/Sky.png").convert_alpha()
ground_surface = pygame.image.load("src/graphics/ground.png").convert()


snail_surface = pygame.image.load("src/graphics/snail/snail1.png").convert_alpha()
snail_rect = snail_surface.get_rect(midbottom=(600, 300))

player_surface = pygame.image.load("src/graphics/player/player_walk_1.png").convert_alpha()
player_rect = player_surface.get_rect(midbottom=(80, 300))
player_iframes = 0
player_hit = False

player_gravity = 0

text_color = (64, 64, 64)
text_bg_color = "#c0e8ec"
text_surface = font.render("pipis", False, text_color)
text_rect = text_surface.get_rect(center=(width / 2,50))

while True:
    # Check Input (Event Loop)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

            # Force quits code
            exit("Game Closed")

    # Draw Elements

    if game_active:
        # Attack Surfaces to the Disp. Surface
        screen.blit(sky_surface, (0, 0))
        screen.blit(orange, (500, height / 2))
        screen.blit(ground_surface, (0, 300))

        pygame.draw.rect(screen, text_bg_color, text_rect)


        screen.blit(text_surface, text_rect)

        # Snail
        snail_rect.x -= 4

        if snail_rect.right < 0:
            snail_rect.left = width

        screen.blit(snail_surface, snail_rect)

        # Player
        player_gravity += 1
        player_rect.y += player_gravity

        if player_hit:
            player_iframes += 1

        if player_rect.bottom > 300:
            player_rect.bottom = 300

        if player_iframes % 10 == 0:
            screen.blit(player_surface, player_rect)

        if player_iframes >= 60:
            player_hit = False
            player_iframes = 0



        # Update Everything

        if player_rect.colliderect(snail_rect) and not player_hit:
            player_hit = True
            game_active = False

        keys = pygame.key.get_pressed()
        if player_rect.bottom == 300 and (keys[pygame.K_SPACE] or (player_rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0])):
            player_gravity = -20
    else:
        screen.fill('Yellow')

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            game_active = True

            snail_rect.x = 600

    pygame.display.update()

    # Cap Framerate
    clock.tick(60)