import pygame
from core.class_Clickable import Clickable
from core.class_Screen import Screen

class BoutonIMG(Clickable):
    def __init__(self, image, position : callable | tuple):
        self.image = image
        if callable(position): self.position = position
        else: self.position = list(position)
        self.taille = self.image.get_size()
        super().__init__(self.rect)

    @property
    def rect(self) -> pygame.Rect:
        if callable(self.position):
            pos = list(self.position())
        else:
            pos = self.position
        return pygame.Rect(*pos, *self.taille)

    @rect.setter
    def rect(self, new_rect: pygame.Rect):
        self.position = list(new_rect.topleft)
        self.taille = self.image.get_size()

    def afficher(self):
        self.afficherfond()
        Screen.screen.blit(self.image, self.position)

    def mise_a_jour(self, nouvelle_pos):
        self.position = nouvelle_pos