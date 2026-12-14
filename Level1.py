# importations
import pygame

# base settings
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
screen.fill((255, 255, 255))



# character settings
character = pygame.Rect(400, 500, 50, 50)
character_speed = 5
vel_y = 10
gravity = 0.5


# controls
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    key_pressed = pygame.key.get_pressed()
    character.x += (key_pressed[pygame.K_RIGHT] - key_pressed[pygame.K_LEFT]) * character_speed

    if key_pressed[pygame.K_SPACE]:
       character.y -= vel_y 
       vel_y -= gravity

    if character.y < 500 and not key_pressed[pygame.K_SPACE]:
        character.y -= vel_y 
        if vel_y > 0 :
            vel_y -= gravity * 2
        else :
            vel_y -= gravity

    if character.y >= 500:
        character.y = 500
        vel_y = 10
        

    screen.fill((255, 255, 255))
    floor1 = pygame.Rect(0, 550, 800, 100)
    pygame.draw.rect(screen, (0, 0, 0), floor1)
    next_level1 = pygame.Rect(100, 400, 100, 10)
    pygame.draw.rect(screen, (0, 0, 0), next_level1)
    plat1 = pygame.Rect(300, 200, 100, 10)
    pygame.draw.rect(screen, (0, 0, 0), plat1)
    pygame.draw.rect(screen, (0, 0, 0), character)
    pygame.display.update()
    clock.tick(60)

pygame.quit()
exit()