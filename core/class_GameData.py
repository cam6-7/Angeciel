import glob, os, pygame

class GameData:
    def __init__(self):
        self._etat = "menu"
        self.camera = 0
        self.niveau = 0
        self.events = []
        self.DIE = pygame.event.custom_type()
        self.START = pygame.event.custom_type()
        self.WIN = pygame.event.custom_type()
        self.BACK = pygame.event.custom_type()
        self.CHANGE = pygame.event.custom_type()
        self.QUIT = pygame.QUIT

    def post_event(self, name_event, name_paramettre = None, value_paramettre = None):
        if hasattr(self, name_event):
            event = getattr(self, name_event)
            pygame.event.post(pygame.event.Event(event, **{name_paramettre: value_paramettre}))
        else:
            raise ValueError(f"L'evenement{name_event} n'existe pas.")

    @property
    def nb_niveau(self):
        return len(glob.glob("objets/plateforme*.json"))

    @property
    def etat(self):
        return self._etat

    @etat.setter
    def etat(self, value):
        self._etat = value
        self.post_event("CHANGE", "etat", value)

    def next_level(self):
        if self.niveau >= self.nb_niveau - 1:
            self.change_level(0)
        else:
            self.change_level(Data.niveau + 1)

    def change_level(self, new_level):
        if 0 <= new_level <= self.nb_niveau - 1:
            self.niveau = new_level
        else:
            raise IndexError(f"Le niveau{new_level} n'existe pas. Niveaux définis que entre 0 et {self.nb_niveau - 1}.")

Data = GameData()