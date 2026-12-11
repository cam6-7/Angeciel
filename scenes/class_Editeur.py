import glob

import pygame

from UI.class_Message import Message
from core.class_GameData import Data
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
        self.creation = False
        Data.camera = -200
        self.souris = pygame.mouse.get_pos()
        self.att = Plateforme((0, 0), [self.souris])
        self.decalage = Data.niveau
        self.fleche_d = BoutonIMG(image_d, (Screen.largeur() - 75, 15))
        self.fleche_g = BoutonIMG(image_g, (200, 15))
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
        self._gestion_objects()
        self._gestion_camera()
        self._gestion_click()
        self._gestion_bouton()
        self._gestion_deplacement()
        self._afficher()

    def _afficher(self):

        Screen.screen.fill((255, 255, 255))
        self.draw_grid()

        for plat in self.plats:
            plat.afficher()
        for pos in self.listespos:
            dessiner_plateforme_texturee(pygame.Rect(*pos, *self.att.rect.size))
        self.att.afficher()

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

    def _gestion_camera(self):
        Data.camera -= Data.camera % 25
        keys = pygame.key.get_pressed()
        if self.action != "deplacer":
            if keys[pygame.K_LEFT]:
                Data.camera -= 25
            elif keys[pygame.K_RIGHT]:
                Data.camera += 25

        camera_max = self.niveau.taille - Screen.largeur() // 2
        camera_min = -200
        Data.camera = max(min(Data.camera, camera_max), camera_min)

    def _gestion_bouton(self):

        if self.BOUTONS["retour"].est_clique:
            Data.post_event("BACK")
        elif self.BOUTONS["plat"].est_clique:
            self.creation = not self.creation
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
        mouse = pygame.mouse.get_pos()
        if mouse[0] > 200:
            if self.action == "rien" and self.creation:
                if pygame.mouse.get_pressed()[0]:
                    self.souris = mouse
                    self.action = "creer"
            elif self.action == "creer":
                if any(  [ (event.type == pygame.MOUSEBUTTONUP and event.button == 1) for event in Data.events]  ) :
                    self.action = "deplacer"
                    self.listespos = [list(self.att.rect_ecran.topleft), list(self.att.rect_ecran.topleft)]
                else:
                    s1 = self.souris
                    s2 = pygame.mouse.get_pos()
                    x1 = self.arrondir25(min(s1[0] + Data.camera, s2[0] + Data.camera), "i")
                    x2 = self.arrondir25(max(s1[0] + Data.camera, s2[0] + Data.camera), "s")
                    y1 = self.arrondir25(min(s1[1], s2[1]), "i")
                    y2 = self.arrondir25(max(s1[1], s2[1]), "s")
                    self.att.maj(x1, y1, x2 - x1, y2 - y1)


    def _gestion_deplacement(self):
        if self.action == "deplacer":
            for event in Data.events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.listespos[-1][1] -= 25
                        self.listespos[-1][0] = self.listespos[-2][0]
                    elif event.key == pygame.K_DOWN:
                        self.listespos[-1][1] += 25
                        self.listespos[-1][0] = self.listespos[-2][0]
                    elif event.key == pygame.K_LEFT:
                        self.listespos[-1][0] -= 25
                        self.listespos[-1][1] = self.listespos[-2][1]
                    elif event.key == pygame.K_RIGHT:
                        self.listespos[-1][0] += 25
                        self.listespos[-1][1] = self.listespos[-2][1]
                    elif event.key == pygame.K_RETURN:
                        if self.listespos[-1] == self.listespos[-2]:
                            plat = Plateforme(self.att.rect.size, [[pos[0] + Data.camera, pos[1]] for pos in self.listespos[:-1]])
                            self.niveau.append(plat)
                            self.att = Plateforme((0, 0), [self.souris])
                            self.listespos.clear()
                            self.action = "rien"
                            self.creation = False
                        else:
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

    @staticmethod
    def arrondir25(nombre, cote):
        if cote == "i":
            nombre = nombre // 25 * 25
        elif cote == "s":
            nombre = nombre // 25 * 25 + 25
        return nombre