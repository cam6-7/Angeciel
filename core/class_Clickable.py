import pygame

from core.class_Mouse import Mouse
from core.class_Screen import Screen
from core.fonction_ressource_path import resource_path
s_click = pygame.mixer.Sound(resource_path("resources/click.mp3"))


class Clickable:
    mouse = Mouse()
    def __init__(self, rect : pygame.Rect):
        self.rect = rect
        self.is_activate = True


    def afficherfond(self, force = False):
        if self.est_survole or force:
            fond_surface = pygame.Surface(self.rect.size, pygame.SRCALPHA)
            fond_surface.fill((80, 80, 80, 150))
            Screen.screen.blit(fond_surface, self.rect)

    @property
    def est_survole(self):
        return self.mouse.touch(self.rect)


    @property
    def est_clique(self):
        if not self.is_activate:
            return False
        if self.mouse.touch(self.rect):
            if self.mouse.had_clic[0]:
                s_click.play()
                return True
        return False