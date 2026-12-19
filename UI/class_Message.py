import pygame
from UI.class_Bouton import Bouton
from core.class_Screen import Screen
from core.class_Timer import Timer

tempsaffichage = 10

class Message(Bouton):
    liste : list= [None,]
    liste_relative : list = [None,]
    def __init__(self, texte, temps = tempsaffichage):
        super().__init__(texte, (0, 0))
        self.timer = Timer(temps, "c", self.afficher)
        Message.liste.append(self)
        for l in range(self.nb_lignes):
            Message.liste_relative.append(self)
        self.decalage = self.taille[0]
        self.position = lambda s: ( Screen.largeur() - s.taille[0] + s.decalage, Screen.hauteur() - ((Message.liste_relative.index(s) + 1) * 40) - s.taille[1] )



    def afficher(self):
        self.decalage *= 0.9
        if self.decalage < 1: self.decalage = 0
        super().afficher()
        if self.est_clique:
            Message.liste.remove(self)
            Message.liste_relative = [m for m in Message.liste_relative if m != self]
            self.timer.stop()