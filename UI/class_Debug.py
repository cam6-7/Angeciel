from core.class_Texte import Texte
from core.class_Screen import Screen
from core.class_Temps import Timer


class Debug(Texte):
    liste = []
    nombre = 0
    def __init__(self, fonction : callable , description : tuple[str, str] = ("", "")):
        super().__init__("", lambda s: (Screen.largeur() - s.taille[0], Debug.liste.index(s) * 40) , couleur= (86, 97, 156))
        self.fonction = fonction
        self.y = 30 * Debug.nombre
        self.description = description
        Debug.liste.append(self)
        Debug.nombre += 1
        Timer(1, "i", self.afficher)

    def afficher(self):
        self.mise_a_jour(str(self.description[0]) + str(self.fonction()) + self.description[1])
        super().afficher()