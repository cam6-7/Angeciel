import pygame

from UI.class_Debug import Debug
from UI.class_Question import Question
from core.class_Mouse import Mouse
from rebuiltobjects import reset
from UI.class_Message import Message
from core.class_GameData import Data
from core.class_Timer import Timer
from scenes.class_Editeur import Editeur
from scenes.class_GameSession import GameSession
from scenes.class_LevelParametersMenu import LevelParametersMenu
from scenes.class_MainMenu import MainMenu
from scenes.class_VictoryMenu import VictoryMenu


class Game:
    etats_retours = {"menu": "menu",
                     "jeu": "menu",
                     "editeur": "menu",
                     "paramettre": "editeur",
                     "victoire": "victoire"}

    etats_scenes = {"menu": MainMenu,
                    "jeu": GameSession,
                    "editeur": Editeur,
                    "paramettre": LevelParametersMenu,
                    "victoire": VictoryMenu}

    def __init__(self):
        Data.events = []
        self.music = pygame.mixer.Sound("resources/musique.mp3")
        self.music.play(2)
        self.clock = pygame.time.Clock()
        self.FPS = 60
        self.scene = self.etats_scenes[Data.etat]()

    def run(self):
        self.get_events()
        self.scene.run()
        Timer.mise_a_jour()
        pygame.display.flip()
        self.clock.tick(self.FPS)
        mouse = Mouse()
        if mouse.is_clic[0] or mouse.is_clic[1]:
            Mouse.last_clic = pygame.time.get_ticks()


    def get_events(self):
        Data.events = pygame.event.get()
        for event in Data.events:
            if event.type == pygame.QUIT:
                Data.etat = "close"
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    Message("\n" + str(pygame.mouse.get_pos()))
                    Message( str(pygame.mouse.get_pos()[0] + Data.camera) + ", " + str(pygame.mouse.get_pos()[1]) + "\n")
                elif event.key == pygame.K_r:
                    Data.etat = "menu"
                    Data.niveau = 0
                    reset()
                elif event.key == pygame.K_s:
                    Data.etat = "menu"
                    Data.niveau = 0
                    reset(True)
                elif event.key == pygame.K_a:
                    Message(Question("comment vous apellez-vous ?"))
                elif event.key == pygame.K_ESCAPE:
                    Data.post_event("BACK")
                elif event.key == pygame.K_d:
                    Data.post_event("DIE")
            elif event.type == Data.BACK:
                Data.etat = self.etats_retours[Data.etat]
            elif event.type == Data.START:
                Data.etat = "jeu"
            elif event.type == Data.DIE:
                Data.etat = "jeu"
            elif event.type == Data.WIN:
                Data.etat = "victoire"
            elif event.type == Data.CHANGE:
                self.scene = self.etats_scenes[event.etat]()
