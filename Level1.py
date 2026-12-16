# importations
import pygame

# base settings
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
screen.fill((255, 255, 255))



# character settings
character = pygame.Rect(400, 500, 10, 10)
character_hitbox = pygame.Rect(character.x, character.y, 10, 10)
character_speed = 5
vel_y = 0
gravity = 0.5
jumping = False
on_ground = True

#block settings
background1 = [(650, 100, 50, 10), 
               (600, 150, 50, 10), 
                (550, 200, 50, 10), 
                (500, 250, 50, 10), 
                (450, 300, 50, 10), 
                (400, 350, 50, 10), 
                (350, 400, 50, 10), 
                (300, 450, 50, 10),
                (0, 400, 30, 200),# Wall block
                (750, 50, 100, 10),#end block
                (0, 510, 800, 100),]#floor block

#functions
def draw_blocks_background(background1):
    for x, y, width, height in background1:
            pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(x, y, width, height))


    
# controls
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    key_pressed = pygame.key.get_pressed()
    vel_x = (key_pressed[pygame.K_RIGHT] - key_pressed[pygame.K_LEFT]) * character_speed
    character.x += vel_x
    for block in background1:
            Block_rect = pygame.Rect(block)
            if character.colliderect(Block_rect ) and vel_x >= 0:
                 character.right = Block_rect.left
            elif character.colliderect(Block_rect) and vel_x < 0:
                 character.left = Block_rect.right

    if key_pressed[pygame.K_SPACE]:
       if jumping == False:
            jumping = True
            vel_y = 10
       on_ground = False

    if on_ground==False:
            jumping = True
            character.y -= vel_y 
            if vel_y > 0 and not key_pressed[pygame.K_SPACE]:
                vel_y -= gravity * 2
            else :
                vel_y -= gravity

    on_ground = False
    for block in background1:
        Block_rect = pygame.Rect(block)
        if character.colliderect(Block_rect ) and vel_y <= 0:
            character.y = Block_rect.y - character.h
            jumping = False
            on_ground = True
            vel_y = 0
        elif character.colliderect(Block_rect) and vel_y > 0:
            character.y = Block_rect.y + Block_rect.h
            vel_y = 0    

    screen.fill((255, 255, 255))
    draw_blocks_background(background1)
    pygame.draw.rect(screen, (0, 0, 0), character)
    pygame.display.update()
    clock.tick(60)

pygame.quit()
exit()