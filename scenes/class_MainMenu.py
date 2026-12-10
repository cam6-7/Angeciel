import pygame
from core.class_Texte import Texte
from UI.class_Bouton import Bouton
from core.class_GameData import Data
from core.class_Screen import Screen
from core.fonction_texture import dessiner_plateforme_texturee


class MainMenu:
    def __init__(self):
        niveau = Data.niveau
        self.BOUTONS  : dict[str, Texte | Bouton] = {
                'titre' : Texte("Bienvenue sur Angeciel", lambda s: (Screen.largeur() //2 - s.taille[0] // 2, 100), taillepolice=70),
                'commencer' : Bouton(f"Faire le niveau {niveau + 1}", lambda s: (Screen.largeur() //2 - s.taille[0] // 2, 310), (0,0, 255)),
                'quitter' : Bouton("Quitter le jeu", lambda s: (Screen.largeur() //2 - s.taille[0] // 2, 390), (255, 0, 0)),
                'editeur' : Bouton("éditeur de niveau", (20, 20), taillepolice= 10)
        }
        if niveau == 0:
            self.BOUTONS['commencer'].mise_a_jour("Commencer le jeu")
    
    def run(self):
        self._check_events()
        self._display()

    def _check_events(self):
        if self.BOUTONS['commencer'].est_clique:
            Data.post_event("START")
        if self.BOUTONS['quitter'].est_clique:
            Data.post_event("QUIT")
        if self.BOUTONS['editeur'].est_clique:
            Data.etat = "editeur"

    def _display(self):
        rect = pygame.Rect(0, 0, Screen.largeur(), Screen.hauteur())
        dessiner_plateforme_texturee(rect)
        for bouton in self.BOUTONS.values():
            bouton.afficher()
