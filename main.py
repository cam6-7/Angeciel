import pygame
pygame.init()

from class_Game import Game
from core.class_GameData import Data


# ==================== VARIABLES DU JEU ====================

game = Game()
print("\ndébut\n")
# ==================== BOUCLE PRINCIPALE ====================
while Data.etat != "close":
    game.run()

pygame.quit()
print("fin sauvergardé")
