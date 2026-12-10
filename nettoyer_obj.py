from class_LevelsCatalogue import LevelsCatalogue

catalogue = LevelsCatalogue()
nb_bon_niv = 4
nombre_de_suppression = 0

for numero in range(nb_bon_niv, len(catalogue)):
    catalogue.remove(catalogue[numero])
    nombre_de_suppression += 1
print("\033[32msupression de", nombre_de_suppression, "niveaux réussi\033[0m")


nombre_de_suppression = 0

for numero in range(len(catalogue)):
    pos = []
    taille = []
    niv = catalogue[numero]
    for obj in niv.plateformes:
        if obj.rect.topleft in pos and obj.rect.size in taille:
            niv.remove(obj)
            nombre_de_suppression += 1
        elif obj.rect.topleft == (0, 0) or obj.rect.left < 0:
            niv.remove(obj)
            nombre_de_suppression += 1
        else:
            pos.append(obj.rect.topleft)
            taille.append(obj.rect.size)

    niv.plateformes.sort(key=lambda x: (- x.nb_positions, x.pos1[0]))
print("\033[32msupression de", nombre_de_suppression, "objets réussi\033[0m")

catalogue.save()