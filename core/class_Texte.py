from core.class_Screen import Screen
import pygame

class Texte:
    def __init__(self, text : str, position: tuple | callable, couleur: tuple | list= (0, 0, 0), taillepolice: int = 30, police: str = "arial"):
        self.text = text
        if callable(position):
            self.position = position
        else: self.position = list(position)
        self.couleur = couleur
        self.taillepolice = taillepolice
        self.police = police
        self.nb_lignes = 0
        _ = self.surface

    @property
    def rect(self) -> pygame.Rect:
        if callable(self.position):
            return  self.surface.get_rect(topleft = self.position(self))
        else:
            return self.surface.get_rect(topleft = self.position)

    @rect.setter
    def rect(self, new_rect: pygame.Rect):
        self.position = list(new_rect.topleft)

    @property
    def taille(self):
        return self.surface.get_rect().size

    @property
    def surface(self):
        font = pygame.font.SysFont(self.police, self.taillepolice)
        surfaces = [font.render(line, True, self.couleur) for line in self.text.split("\n")]
        self.nb_lignes = len(surfaces)
        width = max(s.get_width() for s in surfaces)
        height = sum(s.get_height() for s in surfaces)
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        y = 0
        for s in surfaces:
            surface.blit(s, (0, y))
            y += s.get_height()
        return surface

    def mise_a_jour(self, nouveau_text  : str | bool = False, nouvelle_pos : tuple  | list | bool = False):
        if nouveau_text or nouveau_text == "":
            self.text = nouveau_text
        if nouvelle_pos:
            if callable(nouvelle_pos):
                self.position = nouvelle_pos
            else:
                self.position = list(nouvelle_pos)

    def afficher(self):
        Screen.screen.blit(self.surface, self.rect)