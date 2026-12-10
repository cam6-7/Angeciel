import os, glob, json
from entities.class_Niveau import Niveau

file = os.path.dirname(os.path.abspath(__file__))

class LevelsCatalogue:
    def __init__(self):
        self._levels : list[Niveau] = []
        [self.create(i, [], True) for i in range(len(self))]

    def append(self, niveau):
        self._levels.append(niveau)

    def create(self, numero : int, plateformes : list | tuple, load : bool = False):
        level = Niveau( numero,  plateformes , load)
        self.append(level)
        return level

    def remove(self, niveau):
        os.remove("objets/plateforme" + str(niveau.numero + 1) + ".json")
        self._levels.remove(niveau)

    def __getitem__(self, index):
        return self._levels[index]

    def __len__(self):
        return len(glob.glob(file + "/objets/plateforme*.json"))

    def index(self, niveau):
        i = 0
        for level in self:
            if self[i] == level:
                return i
        raise IndexError("Le niveau n'existe pas")

    def save(self):
        for niv in range(len(self)):
            with open("objets/plateforme" + str(niv + 1) + ".json", "w") as f:
                json.dump([plat.to_dict() for plat in self[niv].plateformes], f, indent=4)