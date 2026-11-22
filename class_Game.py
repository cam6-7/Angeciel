import glob, json, os, sys, pygame
from UI.class_Message import Message
from core.class_GameData import Data
from  entities.class_Joueur import Joueur
from core.class_Screen import Screen
from core.class_Temps import Timer
from entities.class_Niveau import Niveau
from entities.class_Plateforme import Plateforme
from scenes.class_Editeur import Editeur
from scenes.class_GameSession import GameSession
from scenes.class_LevelParametersMenu import LevelParametersMenu
from scenes.class_MainMenu import MainMenu
from scenes.class_VictoryMenu import VictoryMenu

FPS = 60

class Game:
    def __init__(self):
        self.events = []
        self.clock = pygame.time.Clock()
        self.dossier = os.path.dirname(os.path.abspath(__file__))
        self.nombre_de_niveau = len(glob.glob(self.dossier + "/objets/plateforme*.json"))

        for niv in range(1, self.nombre_de_niveau + 1):
            Niveau()
            with open("objets/plateforme" + str(niv) + ".json", "r") as f:
                [Plateforme(niv, plat["taille"], plat["positions"], plat["avance"]) for plat in json.load(f)]

        self.joueur = Joueur()
        self.editeur = Editeur()
        self.paramettre = LevelParametersMenu()
        self.game_session = GameSession(self.joueur, Niveau.actuel.plateformes)
        self.main_menu = MainMenu()
        self.victoy_menu = VictoryMenu()
    def run(self):

        self.get_events()
        self.display_menus()

        Timer.mise_a_jour()
        pygame.display.flip()
        self.clock.tick(FPS)

    def get_events(self):
        self.events = []
        for event in pygame.event.get():
            self.events.append(event)
            if event.type == pygame.QUIT:
                Niveau.changer_etat("close")
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    Message("\n" + str(pygame.mouse.get_pos()))
                    Message( str(pygame.mouse.get_pos()[0] + Screen.camera) + ", " + str(pygame.mouse.get_pos()[1]) + "\n")
                elif event.key == pygame.K_ESCAPE:
                    Data.post_event("BACK")
            elif event.type == Data.BACK:
                liste_etat = {"menu": "menu",
                              "jeu": "menu",
                              "editeur": "menu",
                              "paramettre": "editeur",
                              "test": "editeur",
                              "victoire": "victoire",
                              }
                Niveau.changer_etat(liste_etat[Niveau.etat])
            elif event.type == Data.START:
                Niveau.changer_etat("jeu")
                self.joueur.rect.topleft = (50, 50)
                self.joueur.vitesse = [0, 0]
            elif event.type == Data.DIE:
                self.joueur.rect.topleft = (50, 50)
                self.joueur.vitesse = [0, 0]
            elif event.type == Data.WIN:
                Niveau.changer_etat("victoire")


    def display_menus(self):
        if Niveau.etat == "menu":
            new_editeur = self.main_menu.run(self.joueur)
            if new_editeur: self.editeur = Editeur()
        elif Niveau.etat == "paramettre":
            self.paramettre.run()
        elif Niveau.etat == "editeur":
            self.editeur.run(self.events)
        elif Niveau.etat == "victoire":
            self.victoy_menu.run(self.joueur)
        elif Niveau.etat == "jeu" or Niveau.etat == "test":
            self.game_session.run(Niveau.actuel.plateformes)

    # sauvergarde des objets quand le jeu est fini
    def save(self):
        for niv in range(1, Niveau.nombre + 1):
            with open("objets/plateforme" + str(niv) + ".json", "w") as f:
                json.dump([plat.to_dict() for plat in Niveau.liste[niv - 1].plateformes], f, indent=4)
        for niv in range(Niveau.nombre + 1, self.nombre_de_niveau + 1):
            os.remove(self.dossier + "/objets/plateforme" + str(niv) + ".json")

        print("fin sauvergardé")
        Screen.screen.fill((0, 0, 0))
        pygame.display.flip()
        pygame.quit()
        sys.exit()