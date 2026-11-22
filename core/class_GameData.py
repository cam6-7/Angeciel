import pygame
class GameData:
    def __init__(self):
        self._etat = "menu"
        self.DIE = pygame.event.custom_type()
        self.START = pygame.event.custom_type()
        self.WIN = pygame.event.custom_type()
        self.BACK = pygame.event.custom_type()

    def post_event(self, name_event):
        if hasattr(self, name_event):
            event = getattr(self, name_event)
            pygame.event.post(pygame.event.Event(event))
        else:
            raise ValueError(f"L'evenement{name_event} n'existe pas.")

    @property
    def etat(self):
        return self._etat
    @etat.setter
    def etat(self, value):
        self._etat = value

Data = GameData()