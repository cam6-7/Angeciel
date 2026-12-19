import pygame
from core.class_GameData import Data
from core.fonction_texture import dessiner_plateforme_texturee

class Plateforme:
    def __init__(self, taille, positions , avance : bool = True):
        self.deplacements = {"top": (0, -2), "bottom": (0, 2), "left": (-2, 0), "right": (2, 0)}
        self.positions = list(positions)
        self.initial_avance = avance
        self.avance = avance
        self.nb_positions = len(positions)
        self.nu_position = 0 if avance else self.nb_positions - 1
        self.is_movable = self.nb_positions != 1
        self.rect = pygame.Rect(*self.pos1, *taille)
        self.direction = self.get_direction()
        self.figer = False

    @property
    def pos1(self):
        return self.positions[self.nu_position]

    @property
    def pos2(self):
        if not self.is_movable: return self.pos1
        elif self.avance: return self.positions[self.nu_position + 1]
        else: return self.positions[self.nu_position - 1]

    def get_direction(self) -> str:
        pos = self.rect.topleft
        if pos[1] < self.pos2[1]: return "bottom"
        elif pos[1] > self.pos2[1]: return "top"
        elif pos[0] > self.pos2[0]: return "left"
        elif pos[0] < self.pos2[0]: return "right"
        else: return ""

    def mouvement(self):
        if self.is_movable and not self.figer:
            self.check_avance()
            self.rect.move_ip(*self.deplacements[self.direction])

    def check_avance(self):
        if self.direction != self.get_direction():
            if self.avance:
                self.nu_position += 1
                if self.nu_position + 1 >= self.nb_positions:
                    self.avance = False
            else:
                self.nu_position -= 1
                if self.nu_position <= 0:
                    self.avance = True

            self.rect.topleft = self.pos1
            self.direction = self.get_direction()

    def porte(self, player):
        if self.direction in ("top", "bottom"): tolerance = 2
        else: tolerance = 0
        return (abs(self.rect.top - player.bottom) <= tolerance
                and player.right > self.rect.left
                and player.left < self.rect.right
                and self.is_movable)

    @property
    def rect_ecran(self):
        return self.rect.move(-Data.camera, 0)

    def afficher(self):
        dessiner_plateforme_texturee(self.rect_ecran)

    def maj(self, x, y, l, h):
        if not self.is_movable:
            taille = (l, h)
            self.positions = [(x, y)]
            self.rect = pygame.Rect(*self.pos1, *taille)


    def to_dict(self):
        return {
            "taille": self.rect.size,
            "positions": self.positions,
            "avance": self.initial_avance
        }