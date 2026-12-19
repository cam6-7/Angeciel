from UI.class_Bouton import Bouton


class LittleMenu:
    def __init__(self, plat, niv):
        self.plat = plat
        self.niv = niv
        self.bouton = Bouton("supprimer", self.plat.rect_ecran.topright, couleur= (255, 0, 0))

    def run(self):
        self.bouton.afficher()
        if self.bouton.est_clique :
            self.niv.remove(self.plat)
            return True
        return False