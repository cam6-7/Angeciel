import pygame
from UI.class_Bouton import Bouton
from UI.class_Message import Message
from core.class_GameData import Data
from core.class_Screen import Screen
from core.fonction_texture import dessiner_plateforme_texturee

class LevelParametersMenu:
    BOUTONS = {
            "retour" : Bouton("retour", [0, 50]),
            "dupliquer": Bouton("dupliquer", [0, 400]),
            "supprimer": Bouton("supprimer", [0, 450]),
        }

    def run(self):
        self.gerer_clic()
        self._afficher()


    def _afficher(self):
        rect = pygame.Rect(0, 0, Screen.largeur(), Screen.hauteur())
        dessiner_plateforme_texturee(rect)
        for bouton in self.BOUTONS.values():
            bouton.afficher()

    def gerer_clic(self):
        if self.BOUTONS["retour"].est_clique:
            Data.post_event("BACK")

        elif self.BOUTONS["supprimer"].est_clique:
            if len(Data.catalogue) == 1:
                Message("Erreur, le dernier niveau ne peut etre supprimer")
                return
            niveau = Data.catalogue[Data.niveau]
            Data.change_level(Data.niveau - 1)
            Data.catalogue.remove(niveau)
            Data.etat = "editeur"

        elif self.BOUTONS["dupliquer"].est_clique:
            level = Data.catalogue.create(len(Data.catalogue), Data.catalogue[Data.niveau].plateformes)
            Data.change_level(Data.catalogue.index(level))
            Data.etat = "editeur"
