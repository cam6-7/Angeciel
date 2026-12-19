import pygame
from core.class_Texte import Texte
from core.class_Screen import Screen

vitesse = 2
class Question:
    def __new__(cls, question : str, reponse_type = str):
        reponse = super().__new__(cls)
        cls.__init__(reponse, question, reponse_type)
        return reponse.donnee

    def __init__(self, question : str, reponse_type = str):
        self.texte = ""
        self.donnee = None
        self.question = Texte(question, lambda s: (Screen.largeur() //2 - s.taille[0] // 2, 200), (0, 0, 0), police = "couriernew")
        self.reponse = Texte(self.texte, lambda s: (Screen.largeur() //2 - s.taille[0] // 2, 400), (0, 0, 0), police = "couriernew")
        self.type = reponse_type
        self.decalage = 0
        self.afficher()

    def afficher(self):
        while self.donnee is None:
            self.gerer_events()
            pygame.draw.rect(Screen.screen, (255, 255, 255), (100, 150, Screen.largeur() - 200, 300))
            self.question.afficher()
            self.reponse.afficher()
            self.afficher_trait()
            pygame.display.flip()

    def gerer_events(self):
        for event in pygame.event.get():

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    try:
                        self.donnee = self.type(self.texte)
                    except ValueError:
                        print(self.texte, "ne peut etre tranformee en", self.type.__name__)
                elif event.key == pygame.K_BACKSPACE:
                    if len(self.texte) == 0:
                        self.texte = ""
                    elif self.decalage == 0:
                        self.texte = self.texte[:-1]
                    else:
                        self.texte = self.texte[:-(self.decalage + 1)] + self.texte[-self.decalage:]
                elif event.key == pygame.K_LEFT:
                    self.decalage +=1
                elif event.key == pygame.K_RIGHT:
                    self.decalage -=1
                else:
                    if self.decalage == 0:
                        self.texte += event.unicode
                    else:
                        self.texte = self.inserer(self.texte, event.unicode, - self.decalage)
                if self.decalage < 0: self.decalage = 0
                elif self.decalage > len(self.texte): self.decalage = len(self.texte)
                self.reponse.mise_a_jour(self.texte)
            elif event.type == pygame.QUIT:
                pass
    def afficher_trait(self):
        temps = pygame.time.get_ticks()
        if (temps // (1000 // vitesse ))% 2 == 0:
            trait = pygame.Rect(self.reponse.rect.right - (self.decalage * 18), self.reponse.rect.y, 1, self.reponse.rect.height)
            pygame.draw.rect(Screen.screen, (0, 0, 0), trait)

    @staticmethod
    def inserer(chaine, textee, position):
        return chaine[:position] + textee + chaine[position:]