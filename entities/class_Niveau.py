import json
from entities.class_Plateforme import Plateforme
from pathlib import Path


class Niveau:
    COULEUR = (135, 206, 235)

    def __init__(self, numero : int, plateformes = False):
        self.name = "niveau" + str(numero + 1)
        self.numero = numero
        self.chemin = "objets/plateforme"+ str(numero+1) + ".json"
        if Path(self.chemin).exists():
            with open(self.chemin, "r") as f:
                self.plateformes = [Plateforme(plat["taille"], plat["positions"], plat["avance"]) for plat in json.load(f)]
        else:
            self.plateformes = []
            with open("objets/plateforme" + str(numero + 1) + ".json", "w") as f:
                json.dump([plat.to_dict() for plat in self.plateformes], f, indent=4)
        if plateformes:
            self.plateformes = []
            for plat in plateformes:
                self.append(plat)
    @property
    def taille(self):
        if len(self.plateformes) == 0: return  1000
        else: return max(obj.rect.right for obj in self.plateformes)

    def append(self, plateformes : list[Plateforme] | tuple[Plateforme] | Plateforme):
        if type(plateformes) == Plateforme:
            self.plateformes.append(plateformes)
        elif type(plateformes) == list or type(plateformes) == tuple:
            self.plateformes.extend(plateformes)
        self.save()

    def remove(self, plateformes : list[Plateforme] | tuple[Plateforme] | Plateforme):
        if type(plateformes) == Plateforme:
            self.plateformes.remove(plateformes)
        elif type(plateformes) == list or type(plateformes) == tuple:
            for plat in plateformes:
                self.plateformes.remove(plat)
        self.save()

    def save(self):
        with open(self.chemin, "w") as f:
            json.dump([plat.to_dict() for plat in self.plateformes], f, indent=4)

    def delete(self):
        fichier = Path(self.chemin)
        fichier.unlink(missing_ok=True)