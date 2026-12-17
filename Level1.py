# importations
import pygame

# base settings
pygame.init()
screen = pygame.display.set_mode((1000, 800))
clock = pygame.time.Clock()
screen.fill((255, 255, 255))


# character settings
character = pygame.Rect(30, 740, 10, 10)
character_hitbox = pygame.Rect(character.x, character.y, 10, 10)
character_speed = 5
vel_y = 0
gravity = 0.5
jumping = False
on_ground = True


#Blocks
# Next level acess point
next_level_rect = pygame.Rect(920, 740, 40, 50)
#falling prevention
fall_block = pygame.Rect(0, 1100, 1000, 10)


# Stage 1: 
stage_1_blocks = [
    (0, 0, 16, 800),      
    (984, 0, 16, 800),    
    (16, 760, 220, 40),       
    (270, 760, 170, 40),      
    (480, 760, 190, 40),      
    (715, 760, 269, 40),      
    (242, 728, 24, 12),
    (444, 720, 28, 12),
    (676, 712, 32, 12),
]

# Stage 2
stage_2_blocks = [
    (0, 0, 16, 800),
    (984, 0, 16, 800),
    (16, 760, 100, 40),   
    (110, 715, 110, 14),
    (270, 672, 110, 14),
    (100, 628, 105, 14),
    (260, 584, 115, 14),
    (425, 540, 110, 14),
    (280, 495, 100, 14),
    (430, 450, 115, 14),
    (600, 405, 120, 14),
    (770, 365, 125, 14),
    (520, 650, 150, 14),
    (710, 610, 140, 14),
]

# Stage 3
stage_3_blocks = [
    (0, 0, 16, 800),
    (984, 0, 16, 800),
    (16, 760, 320, 40),    
    (660, 760, 324, 40),      
    (80, 520, 90, 14),
    (220, 485, 24, 14),
    (295, 450, 22, 14),
    (370, 415, 24, 14),
    (450, 380, 80, 14),  
    (585, 345, 22, 14),
    (660, 310, 22, 14),
    (735, 275, 24, 14),
    (815, 250, 110, 14),
]

# Stage 4
stage_4_blocks = [
    (0, 0, 16, 800),
    (984, 0, 16, 800),
    (16, 760, 968, 40),
    (120, 700, 120, 14),
    (295, 650, 95, 14),
    (445, 600, 95, 14),
    (300, 545, 90, 14),
    (140, 490, 95, 14),
    (290, 430, 110, 14),
    (455, 375, 110, 14),
    (620, 325, 110, 14),
    (520, 265, 85, 14),
    (665, 220, 95, 14),
    (810, 190, 160, 14),
]

#Level 1 parts
levels = [
    stage_1_blocks,
    stage_2_blocks,
    stage_3_blocks,
    stage_4_blocks,
]

#Level settings
current_level = 0
current_stage = 0
background1 = levels[current_stage]


#functions
def draw_blocks_background(background1):
    for x, y, width, height in background1:
            pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(x, y, width, height))


    
# controls
run = True
while run:
    # Quit event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    #Left and right movement
    key_pressed = pygame.key.get_pressed()
    vel_x = (key_pressed[pygame.K_RIGHT] - key_pressed[pygame.K_LEFT]) * character_speed
    character.x += vel_x

    #horizontal collision
    for block in background1:
            Block_rect = pygame.Rect(block)
            if character.colliderect(Block_rect ) and vel_x >= 0:
                 character.right = Block_rect.left
            elif character.colliderect(Block_rect) and vel_x < 0:
                 character.left = Block_rect.right
        
    #Jumping
    if key_pressed[pygame.K_SPACE]:
       if jumping == False:
            jumping = True
            vel_y = 10
       on_ground = False

    #Falling/Gravity
    if on_ground==False:
            jumping = True
            character.y -= vel_y 
            if vel_y > 0 and not key_pressed[pygame.K_SPACE]:
                vel_y -= gravity * 2
            else :
                vel_y -= gravity

    #vertical collision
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
    
    #Next level access
    if character.colliderect(next_level_rect):
        if current_level + 1 < len(levels):
            current_level += 1
            background1 = levels[current_level]
            character.topleft = (30, 740)
            vel_y = 0

    if character.colliderect(fall_block):
        character.topleft = (30, 740)
        vel_y = 0
        jumping = False
        on_ground = True

    #Visuals
    screen.fill((255, 255, 255))
    draw_blocks_background(background1)
    pygame.draw.rect(screen, (80, 220, 140), next_level_rect)
    pygame.draw.rect(screen, (0, 0, 0), character)
    pygame.display.update()
    clock.tick(60)

pygame.quit()
exit()