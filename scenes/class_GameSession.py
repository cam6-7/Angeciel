import pygame

from UI.class_TexteD import TexteD
from core.class_Screen import Screen
from core.fonction_texture import dessiner_plateforme_texturee
from entities.class_Joueur import Joueur
from entities.class_Niveau import Niveau
from entities.class_Nuage import Nuage
from entities.class_Plateforme import Plateforme

GRAVITE = 1
VITESSE_SAUT = -16
VITESSE_CHUTE_MAX = 50
VITESSE_HORIZONTALE = 7

nb_nuage = 7
for i in range(nb_nuage):
    Nuage()

class GameSession:
    aide1 = TexteD('Utilisez les\nflèches directionnelles\npour vous déplacer', (50, 425), taillepolice=20)
    aide2 = TexteD("Appuyez sur espace\npour sauter", (500, 440), taillepolice=20)
    aide3 = TexteD("Attention\nà ne pas tomber", (1200, 330), taillepolice=20)
    aide4 = TexteD("Sautez\nIl n'y a aucun dégat de chute!", (3300, 50), taillepolice=20)
    aide5 = TexteD("Bravo,\nvous avez fini le tutoriel,\nbonne chance pour\nla suite !", (4700, 150), taillepolice=20)

    def __init__(self, player : Joueur, plats : list[Plateforme]):
        self.player =  player
        self.plats = plats

    def run(self, plats : list[Plateforme]):
        self.plats = plats
        self._moveobjects()
        self._display()

    @property
    def au_sol(self):
        for plat in self.plats:
            if 0 <= plat.rect.top - self.player.rect.bottom < 3 :
                if plat.rect.left - self.player.rect.right < 3 and self.player.rect.left - plat.rect.right < 3:
                    return plat
        return None

    def _moveplayer(self):
        keys = pygame.key.get_pressed()
        if self.player.est_porte(self.plats):
            plat = self.player.est_porte(self.plats)
            self.player.rect.bottom = plat.rect.top
            self.player.vitesse = [0, 0]
            self.player.bougertoucher(plat.direction, 2, self.plats)


        # vitesse horizontale
        self.player.vitesse[0] = 0
        if keys[pygame.K_LEFT]: self.player.vitesse[0] -= VITESSE_HORIZONTALE
        if keys[pygame.K_RIGHT]:  self.player.vitesse[0] += VITESSE_HORIZONTALE

        # vitesse verticale
        self.player.vitesse[1] += GRAVITE
        if self.au_sol:
            if keys[pygame.K_SPACE]: self.player.vitesse[1] = VITESSE_SAUT
            else: self.player.vitesse[1] = 0
        self.player.vitesse[1] = min(self.player.vitesse[1], VITESSE_CHUTE_MAX)

        # deplacements
        if self.player.vitesse[0] > 0: self.player.bougertoucher("right", abs(self.player.vitesse[0]), self.plats)
        elif self.player.vitesse[0] < 0: self.player.bougertoucher("left", abs(self.player.vitesse[0]), self.plats)
        if self.player.vitesse[1] > 0: self.player.bougertoucher("bottom", abs(self.player.vitesse[1]), self.plats)
        elif self.player.vitesse[1] < 0: self.player.bougertoucher("top", abs(self.player.vitesse[1]), self.plats)

    def _moveplats(self):
        for plat in self.plats:
            plat.mouvement()
            if plat.is_movable and self.player.touch(plat):
                if plat.direction == "bottom": self.player.rect.top = plat.rect.bottom
                elif plat.direction == "top": self.player.rect.bottom = plat.rect.top
                elif plat.direction == "left": self.player.rect.right = plat.rect.left
                elif plat.direction == "right": self.player.rect.left = plat.rect.right
                if self.player.touch(self.plats): self.player.die()

    def _moveobjects(self):
        self._moveplats()
        self._moveplayer()

        self.player.limit_move()
        Screen.camera = max(0, min(self.player.rect.x - Screen.largeur() // 2, Niveau.actuel.taille - Screen.largeur()))

    def _display(self):
        Screen.screen.fill(Niveau.actuel.couleur)

        # Nuages
        for pos in Nuage.liste:
            pos.afficher()

        # Plateformes et ascenseurs
        for obj in Niveau.actuel.plateformes:
            dessiner_plateforme_texturee(obj.rect.move(- Screen.camera, 0))

        # Joueur
        self.player.afficher()

        # Aides pour le niveau 1
        if Niveau.en_cours == 1:
            self.aide1.move(Screen.camera, self.player.rect_ecran)
            self.aide2.move(Screen.camera, self.player.rect_ecran)
            self.aide3.move(Screen.camera, self.player.rect_ecran)
            self.aide4.move(Screen.camera, self.player.rect_ecran)
            self.aide5.move(Screen.camera, self.player.rect_ecran)
