import json
from entities.class_Plateforme import Plateforme


class Niveau:
    COULEUR = (135, 206, 235)

    def __init__(self, numero : int, plateformes : list | tuple, load : bool = False):
        self.name = "niveau" + str(numero + 1)
        self.numero = numero
        if load:
            with open("objets/plateforme" + str(numero + 1) + ".json", "r") as f:
                self.plateformes = [Plateforme(plat["taille"], plat["positions"], plat["avance"]) for plat in json.load(f)]
        else:
            self.plateformes: list = list(plateformes)
            with open("objets/plateforme" + str(numero + 1) + ".json", "w") as f:
                json.dump([plat.to_dict() for plat in self.plateformes], f, indent=4)

    @property
    def taille(self):
        if len(self.plateformes) == 0: return  1000
        else: return max(obj.rect.right for obj in self.plateformes)

    def append(self, plateformes : list[Plateforme] | tuple[Plateforme] | Plateforme):
        if type(plateformes) == Plateforme:
            self.plateformes.append(plateformes)
        else:
            self.plateformes.extend(plateformes)

    def remove(self, plateformes : list[Plateforme] | tuple[Plateforme] | Plateforme):
        if type(plateformes) == Plateforme:
            self.plateformes.remove(plateformes)
        else:
            for plat in plateformes:
                self.plateformes.remove(plat)

