import pygame

from UI.class_Debug import Debug
from UI.class_Message import Message
from core.class_GameData import Data
from core.class_Screen import Screen
from UI.class_Bouton import Bouton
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
        Screen.camera = -200
        self.souris = pygame.mouse.get_pos()
        self.att = Plateforme((0, 0), [self.souris])
        self.decalage = Data.niveau
        self.fleche_d = BoutonIMG(image_d, (Screen.largeur() - 75, 15))
        self.fleche_g = BoutonIMG(image_g, (200, 15))
        self.boutons = {
            "retour" : Bouton("Retour", [10, 50], (255, 255, 255)),
            "creer" : Bouton("Creer un \nnouveau niveau", [10, 200], (255, 255, 255), taillepolice= 25),
            "paramettre" : Bouton("paramettre\ndu niveau", [10, 275], (255, 255, 255)),
            "plat" : Bouton("créer une\nplateforme", [10, 400], (255, 255, 255))}
        self.boutons_n = [Bouton(level.name, (0, 0), (255, 255, 255)) for level in Data.catalogue]
        self.listespos = []
        Debug(lambda : self.listespos)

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

        for plat in Data.catalogue[Data.niveau].plateformes:
            plat.afficher()
        for pos in self.listespos:
            dessiner_plateforme_texturee(pygame.Rect(*pos, *self.att.rect.size))
        self.att.afficher()

        pygame.draw.rect(Screen.screen, (0, 0, 0), (0, 0, 200, Screen.hauteur()))
        pygame.draw.rect(Screen.screen, (0, 0, 0), (0, 0, Screen.largeur(), 75))

        for bouton in self.boutons.values():
            bouton.afficher()
        for bouton in self.boutons_n:
            bouton.afficher()

        self.fleche_g.afficher()
        self.fleche_d.afficher()

    def _gestion_objects(self):

        self.fleche_d.mise_a_jour(nouvelle_pos=(Screen.largeur() - 75, 15))

        for plat in Data.catalogue[Data.niveau].plateformes:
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
        Screen.camera -= Screen.camera % 25
        keys = pygame.key.get_pressed()
        if self.action != "deplacer":
            if keys[pygame.K_LEFT]:
                Screen.camera -= 25
            elif keys[pygame.K_RIGHT]:
                Screen.camera += 25

        camera_max = Data.catalogue[Data.niveau].taille - Screen.largeur() // 2
        camera_min = -200
        Screen.camera = max(min(Screen.camera, camera_max), camera_min)

    def _gestion_bouton(self):

        if self.boutons["retour"].est_clique:
            Data.post_event("BACK")
        elif self.boutons["creer"].est_clique:
            Data.catalogue.create(len(Data.catalogue), [])
            self.boutons_n = [Bouton(level.name, (0, 0), (255, 255, 255)) for level in Data.catalogue]
            Data.change_level(len(Data.catalogue) - 1)
            self.decalage = len(Data.catalogue) - 1
        elif self.boutons["paramettre"].est_clique:
            Data.etat = "paramettre"
        elif self.boutons["plat"].est_clique:
            self.creation = not self.creation
        for b in self.boutons_n:
            if b.est_clique:
                Data.change_level(self.boutons_n.index(b))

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
                    Message("lacher")
                else:
                    s1 = self.souris
                    s2 = pygame.mouse.get_pos()
                    x1 = self.arrondir25(min(s1[0] + Screen.camera, s2[0] + Screen.camera), "i")
                    x2 = self.arrondir25(max(s1[0] + Screen.camera, s2[0] + Screen.camera), "s")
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
                            plat = Plateforme(self.att.rect.size, [[pos[0] + Screen.camera, pos[1]] for pos in self.listespos[:-1]])
                            Data.catalogue[Data.niveau].append(plat)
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