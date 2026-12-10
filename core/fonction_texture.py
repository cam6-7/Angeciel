from core.class_Screen import Screen
from core.fonction_ressource_path import resource_path
import pygame


image = pygame.image.load(resource_path( "resources/texture.jpg"))
image = image.convert_alpha()
texture_plateforme = pygame.transform.scale(image, (200, 200))

def dessiner_plateforme_texturee(rect):
    #Dessine la texture répétée sur tout le rect donnée
    largeur, hauteur = texture_plateforme.get_size()
    surface = pygame.Surface(rect.size, pygame.SRCALPHA)
    for x in range(0, rect.width, largeur):
        for y in range(0, rect.height, hauteur):
            surface.blit(texture_plateforme, (x, y))
    Screen.screen.blit(surface, (rect.x, rect.y))