#importations
import keyboard 
import pygame
import time

#base settings
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

#character settings
character = pygame.Rect(400, 300, 50, 50)
character_speed = 5

#controls
run=True
while run:
    try:  
        key_pressed = pygame.key.get_pressed() 
        character.x += (key_pressed[pygame.K_RIGHT] - key_pressed[pygame.K_LEFT]) * character_speed
        if key_pressed[pygame.K_SPACE]:
            character.y -= 1
        elif character.y < 300:
            character.y += 1
    except:
        break
    
pygame.quit()
exit()