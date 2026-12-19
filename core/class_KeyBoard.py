import pygame
from core.class_GameData import Data


class Keyboard:

    @staticmethod
    def is_pressed(key):
        key =  pygame.key.key_code(key)
        keys = pygame.key.get_pressed()
        if keys[key]:
            return True
        else:
            return False

    @staticmethod
    def have_pressed(key):
        key =  pygame.key.key_code(key)
        for event in Data.events:
            if event.type == pygame.KEYDOWN:
                if event.key == key:
                    return True
        return False

    @staticmethod
    def had_pressed(key):
        key = pygame.key.key_code(key)
        for event in Data.events:
            if event.type == pygame.KEYUP:
                if event.key == key:
                    return True
        return False