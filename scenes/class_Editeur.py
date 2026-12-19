import glob

import pygame

from UI.class_Debug import Debug
from UI.class_LittleMenu import LittleMenu
from UI.class_Message import Message
from UI.class_Question import Question
from core.class_GameData import Data
from core.class_KeyBoard import Keyboard
from core.class_Mouse import Mouse
from core.class_Screen import Screen
from UI.class_Bouton import Bouton
from entities.class_Niveau import Niveau
from entities.class_Plateforme import Plateforme
from core.fonction_texture import dessiner_plateforme_texturee
from core.fonction_ressource_path import resource_path
from UI.class_BoutonIMG import BoutonIMG

image_d = pygame.image.load(resource_path("resources/flèche2.png"))
image_g = pygame.transform.flip(pygame.image.load(resource_path("resources/flèche2.png")), True, False)

class Editeur:
    def __init__(self):
        self.action = "rien"
        self.creation = 0
        self.displayedit = True
        Data.camera = -200
        self.souris = Mouse()
        self.clavier = Keyboard()
        self.att = Plateforme((0, 0), [self.souris.position])
        self.decalage = Data.niveau
        self.fleche_d = BoutonIMG(image_d, (Screen.largeur() - 75, 15))
        self.fleche_g = BoutonIMG(image_g, (200, 15))
        self.LM = False
        self.BOUTONS = {
            "retour" : Bouton("Retour", [10, 50], (255, 255, 255)),
            "plat": Bouton("Edition", [10, 150], (255, 255, 255)),
            "creer" : Bouton("Nouveau\n niveau", [10, 250], (255, 255, 255)),
            "dupliquer": Bouton("Dupliquer", [10, 325], (255, 255, 255)),
            "supprimer": Bouton("Supprimer", [10, 400], (255, 255, 255)),
        }
        self.listespos = []
        self.creationUI()

    def creationUI(self):
        self.boutons_n = [Bouton('niveau' + str(level+ 1), (0, 0), (255, 255, 255)) for level in range(len(glob.glob("objets/plateforme*.json")))]
        self.niveau = Niveau(Data.niveau)
        self.plats = self.niveau.plateformes

    def run(self):
        self._afficher()
        self._gestion_objects()
        self._gestion_camera()
        self._gestion_bouton()
        self._gestion_click()
        self._gestion_deplacement()

    def _afficher(self):

        Screen.screen.fill((255, 255, 255))
        self.draw_grid()

        for plat in self.plats:
            plat.afficher()
        for pos in self.listespos:
            dessiner_plateforme_texturee(pygame.Rect(*pos, *self.att.rect.size))
        self.att.afficher()
        if self.displayedit:
            pygame.draw.rect(Screen.screen, (0, 0, 0), (0, 0, 200, Screen.hauteur()))
            pygame.draw.rect(Screen.screen, (0, 0, 0), (0, 0, Screen.largeur(), 75))

            for bouton in self.BOUTONS.values():
                bouton.afficher()
            for bouton in self.boutons_n:
                bouton.afficher()

            self.fleche_g.afficher()
            self.fleche_d.afficher()

    def _gestion_objects(self):

        self.fleche_d.mise_a_jour(nouvelle_pos=(Screen.largeur() - 75, 15))

        for plat in self.plats:
            plat.mouvement()

        pos = [250, 30]
        for index, bouton in enumerate(self.boutons_n):
            pos[0] += 50
            bouton.mise_a_jour(nouvelle_pos=pos)
            bouton.is_activate = True
            if index < self.decalage:
                bouton.is_activate = False
                pos = [250, 30]
            elif index == self.decalage:
                pos = list(bouton.rect.topright)
            elif bouton.rect.right < Screen.largeur() - 100:
                pos = list(bouton.rect.topright)
            else:
                bouton.is_activate = False
                pos[0] -= 50
        colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]
        self.BOUTONS["plat"].couleur = colors[self.creation]

    def _gestion_camera(self):
        Data.camera -= Data.camera % 25
        if self.action == "rien":
            if self.clavier.is_pressed("left"):
                Data.camera -= 25
            if self.clavier.is_pressed("right"):
                Data.camera += 25
            if self.clavier.have_pressed("e"):
                self.displayedit = not self.displayedit

        camera_max = self.niveau.taille - Screen.largeur() // 2
        if self.displayedit:
            camera_min = -200
        else:
            camera_min = 0
        Data.camera = max(min(Data.camera, camera_max), camera_min)

    def _gestion_bouton(self):
        if self.LM:
            clic = self.LM.run()
            if clic: self.LM = False
        if not self.displayedit:
            return
        elif self.BOUTONS["retour"].est_clique:
            Data.post_event("BACK")
        elif self.BOUTONS["plat"].est_clique:
            self.creation += 1
            if self.creation > 2:
                self.creation = 0
        elif self.BOUTONS["creer"].est_clique:
            Niveau(Data.nb_niveau)
            Data.change_level(Data.nb_niveau - 1)
            self.decalage = Data.nb_niveau - 1
            self.creationUI()
        elif self.BOUTONS["dupliquer"].est_clique:
            Niveau(Data.nb_niveau, self.plats)
            Data.change_level(Data.nb_niveau - 1)
            self.decalage = Data.nb_niveau - 1
            self.creationUI()
        elif self.BOUTONS["supprimer"].est_clique:
            if Data.nb_niveau != Data.niveau + 1:
                Message("Erreur, pour l'instant,\nil est uniquement possible\nde supprimer le dernier niveaux")
                return
            elif Data.nb_niveau == 1:
                Message("Erreur, le dernier niveau ne peut être supprimer")
                return
            self.niveau.delete()
            Data.change_level(Data.niveau - 1)
            self.decalage = Data.nb_niveau - 1
            self.creationUI()
        for b in self.boutons_n:
            if b.est_clique:
                Data.change_level(self.boutons_n.index(b))
                self.niveau = Niveau(Data.niveau)
                self.plats = self.niveau.plateformes

        if self.fleche_g.est_clique:
            self.decalage -= 1
        elif self.fleche_d.est_clique:
            self.decalage += 1

        right_last_bouton = self.boutons_n[-1].rect.right
        width_previous_bouton = self.boutons_n[self.decalage - 1].rect.width
        if right_last_bouton + width_previous_bouton < Screen.largeur() - 100: # si on peut decaler vers la droite pour avoir un bouton de plus
            self.decalage -= 1
        if self.decalage < 0: self.decalage = 0




    def _gestion_click(self):
        if self.souris.had_clic[1] and self.checkmouse():
            if self.action == "rien":
                touch = False
                for plat in self.plats:
                    if self.souris.touch(plat.rect_ecran) and not touch:
                        self.LM = LittleMenu(plat, self.niveau)
                        plat.figer = True
                        touch = True
                    else:
                        plat.figer = False
                if not touch:
                    self.LM = False
        elif self.souris.had_clic[0]:
            if self.action == "creer":
                self.checkmouse(True)
                if self.creation == 1:
                    self.niveau.append(self.att)
                    self.att = Plateforme((0, 0), [self.souris.position])
                    self.souris.clear()
                    self.action = "rien"
                elif self.creation == 2:
                    self.action = "deplacer"
                    self.listespos = [list(self.att.rect_ecran.topleft), list(self.att.rect_ecran.topleft)]
            elif self.action == "rien":
                for plat in self.plats:
                    plat.figer = False
                self.LM = False
        elif self.souris.have_clic[0] and self.checkmouse():
            if self.action == "rien" and self.creation != 0 and not self.LM:
                self.souris.save()
                self.action = "creer"
        elif self.souris.is_clic[0]:
            if self.action == "creer":
                self.checkmouse(True)
                s1 = self.souris.load(0)
                s2 = self.souris.position
                x1 = self.arrondir25(min(s1[0] + Data.camera, s2[0] + Data.camera), "i")
                x2 = self.arrondir25(max(s1[0] + Data.camera, s2[0] + Data.camera), "s")
                y1 = self.arrondir25(min(s1[1], s2[1]), "i")
                y2 = self.arrondir25(max(s1[1], s2[1]), "s")
                self.att.maj(x1, y1, x2 - x1, y2 - y1)


    def checkmouse(self, force = False):
        if force:
            self.souris.position = max(self.souris.position[0], self.out_zone[0]), max(self.souris.position[1], self.out_zone[1])

        return self.souris.position[0] >= self.out_zone[0] and self.souris.position[1] >= self.out_zone[1]

    @property
    def out_zone(self):
        zones = ((0, 0), (200, 75))
        if self.displayedit:
            return zones[1]
        else:
            return zones[0]

    def _gestion_deplacement(self):
        if self.action == "deplacer":
            if self.clavier.is_pressed("up"):
                self.listespos[-1][1] -= 5
                self.listespos[-1][0] = self.listespos[-2][0]
            elif self.clavier.is_pressed("down"):
                self.listespos[-1][1] += 5
                self.listespos[-1][0] = self.listespos[-2][0]
            elif self.clavier.is_pressed("left"):
                self.listespos[-1][0] -= 5
                self.listespos[-1][1] = self.listespos[-2][1]
            elif self.clavier.is_pressed("right"):
                self.listespos[-1][0] += 5
                self.listespos[-1][1] = self.listespos[-2][1]
            elif self.clavier.have_pressed("return"):
                if self.listespos[-1] == self.listespos[-2]:
                    plat = Plateforme(self.att.rect.size, [[pos[0] + Data.camera, pos[1]] for pos in self.listespos[:-1]])
                    self.niveau.append(plat)
                    self.att = Plateforme((0, 0), [self.souris.position])
                    self.listespos.clear()
                    self.souris.clear()
                    self.action = "rien"
                    self.creation = 0
                else:
                    self.listespos[-1] = [self.arrondir25(self.listespos[-1][0], "p"), self.arrondir25(self.listespos[-1][1], "p")]
                    self.listespos.append(self.listespos[-1].copy())
    @staticmethod
    def draw_grid(surface=Screen.screen, cell_size=25):
        w, h = surface.get_size()
        # lignes verticales
        for x in range(0, w, cell_size):
            pygame.draw.line(surface, (0, 0, 0), (x, 0), (x, h))
        # lignes horizontales
        for y in range(0, h, cell_size):
            pygame.draw.line(surface, (0, 0, 0), (0, y), (w, y))

    def arrondir25(self, nombre, cote):
        if cote == "i":
            nombre = nombre // 25 * 25
        elif cote == "s":
            nombre = nombre // 25 * 25 + 25
        elif cote == "p":
            if nombre % 25 <= 12:
                nombre = self.arrondir25(nombre, "i")
            else:
                nombre = self.arrondir25(nombre, "s")
        return nombre