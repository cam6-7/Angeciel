import pygame
from core.class_Texte import Texte
from UI.class_Bouton import Bouton
from core.class_GameData import Data
from core.class_Screen import Screen
from core.fonction_texture import dessiner_plateforme_texturee

class VictoryMenu:
    def __init__(self):
        niveau = Data.niveau
        self.BOUTONS = {
                'titre' : Texte(f"Vous avez fini le niveau {niveau + 1}", lambda s: (Screen.largeur() //2 - s.taille[0] // 2, 150), taillepolice=70),
                'suivant' : Bouton("Niveau suivant", lambda s: (Screen.largeur() //2 - s.taille[0] // 2, 310), (0, 0, 255)),
                'recommencer' : Bouton(f"Refaire le niveau {niveau + 1}", lambda s: (Screen.largeur() //2 - s.taille[0] // 2, 400), (0, 255, 0)),
                'quitter' : Bouton("Quitter le jeu", lambda s: (Screen.largeur() //2 - s.taille[0] // 2, 490), (255, 0, 0)),
        }
        if niveau == len(Data.catalogue):
            self.BOUTONS['suivant'].mise_a_jour("Recommencer le jeu")
        else:
            self.BOUTONS['suivant'].mise_a_jour("Niveau suivant")

    def run(self):
        self._check_events()
        self._display()

    def _check_events(self):
        if self.BOUTONS['suivant'].est_clique:
            Data.next_level()
            Data.post_event("START")
        if self.BOUTONS['recommencer'].est_clique:
            Data.post_event("START")
        if self.BOUTONS['quitter'].est_clique:
            Data.etat = "close"

    def _display(self):
        rect = pygame.Rect(0, 0, Screen.largeur(), Screen.hauteur())
        dessiner_plateforme_texturee(rect)
        for bouton in self.BOUTONS.values():
            bouton.afficher()
