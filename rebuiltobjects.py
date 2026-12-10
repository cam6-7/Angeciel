from pathlib import Path
import shutil

dossier1 = Path("objets")
dossier2 = Path("objetssaved")

for fichier in dossier2.iterdir():
    if fichier.is_file():
        shutil.copy2(fichier, dossier1 / fichier.name)
        print(f"Copié : {fichier.name}")