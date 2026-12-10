import pygame, random
from core.class_Screen import Screen
from core.fonction_ressource_path import resource_path

image = pygame.image.load(resource_path("resources/nuage.png"))

class Nuage:
    liste = []
    def __init__(self):
        self.vitesse = random.randint(5, 20) / 10 # entre 0.5 et 2.0
        facteur =  random.randint(5, 15) / 10 # entre 0.5 et 1.5
        w, h = image.get_size()
        self.image = pygame.transform.scale(image, (w * facteur, h * facteur))
        self.position = [0, random.choice([0, 50, 75, 100, 125, 150])]
        Nuage.liste.append(self)

    def bouger(self):
        self.position[0] += self.vitesse
        if self.position[0] > Screen.largeur():
            self.position = [-200, random.randint(0, random.choice([50, 75, 100]))]
            self.vitesse = random.randint(8, 18) / 10

    def afficher(self):
        rect = pygame.Rect(self.position[0], self.position[1], *self.image.get_size())
        Screen.screen.blit(self.image, rect)