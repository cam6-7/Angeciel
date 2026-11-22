import pygame
from core.class_GameData import Data
from entities.class_Niveau import Niveau
from core.class_Screen import Screen
from core.fonction_ressource_path import resource_path
from typing import ClassVar

# images
image_player_g = pygame.image.load(resource_path("resources/image_player_g.png"))
image_player_d = pygame.image.load(resource_path("resources/image_player_d.png"))

class Joueur:
    ply: ClassVar["Joueur"] = None
    def __init__(self):
        self.rect = pygame.Rect(50, 50, 25, 25)
        self.taille = [25, 25]
        self.vitesse = [0, 0]
        self.image = pygame.image.load(resource_path("resources/image_player_d.png"))
        Joueur.ply = self

    # avance jusqu'a touche quelque chose
    def bougertoucher(self, direction, vitesse, plats):
        for _ in range(vitesse):
            rect = self.rect.copy()
            if direction == "top":
                self.rect.move_ip(0, -1)
            elif direction == "bottom":
                self.rect.move_ip(0, 1)
            elif direction == "left":
                self.rect.move_ip(-1, 0)
            elif direction == "right":
                self.rect.move_ip(1, 0)
            for plat in plats:
                if self.touch(plat):
                    self.rect = rect.copy()
                    if direction == "top" or direction == "bottom":
                        self.vitesse[1] = 0
                    return

    # regarde si le joueur touche au moin un des objets donnes
    # (qui peuvent etre sous forme de liste, ou non et peuvent etre des rect ou des objects qui en ont un)
    def touch(self, objects) -> bool:
        if not type(objects) is list : objects = [objects]
        for obj in objects:
            if hasattr(obj, "rect"): rect = obj.rect
            elif type(obj) is pygame.Rect: rect = obj
            else: raise TypeError

            if self.rect.colliderect(rect): return True
        return False

    def est_porte(self, plats):
        for plat in plats:
            if plat.porte(self):
                return plat
        return False

    @staticmethod
    def die():
        Data.post_event("DIE")

    def afficher(self):
        Screen.screen.blit(self.image, self.rect_ecran)

    def limit_move(self):
        # si on va trop a gauche
        if self.rect.left < 0:
            self.rect.left = 0
        # si on va trop a droite
        elif self.rect.right > Niveau.actuel.taille:
            Data.post_event("WIN")

        # si on va trop haut
        if self.rect.y < 0:
            self.rect.y = 0
            self.vitesse[1] = 0

        # si on va trop bas
        elif self.rect.bottom >= Screen.hauteur():
            self.die()

    @property
    def rect_ecran(self):
        return self.rect.move(-Screen.camera, 0)
