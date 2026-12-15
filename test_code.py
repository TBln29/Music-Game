import pygame
from pygame.locals import *

pygame.init()
ecran = pygame.display.set_mode((600, 600))
horloge = pygame.time.Clock()

# Création des rectangles
joueur = pygame.Rect(200, 500, 50, 50)
plateforme = pygame.Rect(200, 0, 50, 50)

run = True
while run:
    horloge.tick(60)
    # Déplacer la plateforme
    plateforme.y += 4
    # Vérification collision
    if joueur.colliderect(plateforme):
        plateforme.y = joueur.top - plateforme.height

    # Dessin
    ecran.fill((255, 255, 255))
    pygame.draw.rect(ecran, (0, 255, 0), joueur)
    pygame.draw.rect(ecran, (0, 0, 255), plateforme)
    pygame.display.flip()
pygame.quit()