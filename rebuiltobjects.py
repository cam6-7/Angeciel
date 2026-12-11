from pathlib import Path
import shutil
def reset(inverse = False):
    dossier1 = Path("objets")
    dossier2 = Path("objetssaved")

    if inverse:
        dossier2, dossier1 = dossier1, dossier2

    for element in dossier1.iterdir():
        element.unlink()

    for fichier in dossier2.iterdir():
        shutil.copy2(fichier, dossier1 / fichier.name)

    print("\033[32m")
    print("DONE !")
    print("\033[0m")
