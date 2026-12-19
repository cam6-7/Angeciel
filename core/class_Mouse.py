import pygame

from core.class_GameData import Data


class Mouse:
    last_clic = 0
    def __init__(self):
        self._saved_pos = []

    def save(self, pos : tuple[int, int] = (-1, -1)):
        if pos == (-1, -1): pos = self.position
        self._saved_pos.append(pos)

    def load(self, index : int) -> tuple[int, int]:
        try:
            return self._saved_pos[index]
        except IndexError:
            raise IndexError(f"La position demandée: {index} n'est pas dans: {self._saved_pos}")

    def clear(self):
        self._saved_pos = []

    def touch(self, rect : pygame.Rect) -> bool:
        return rect.collidepoint(self.position)

    def touch_one(self, rects : list[pygame.Rect] | tuple[pygame.Rect]) -> pygame.Rect | bool:
        for rect in rects:
            if self.touch(rect):
                return rect
        return False

    @property
    def position(self) -> tuple[int, int]:
        return pygame.mouse.get_pos()

    @position.setter
    def position(self, pos : tuple[int, int]):
        pygame.mouse.set_pos(pos)

    @property
    def is_clic(self)-> tuple[bool, bool]:
        a = pygame.mouse.get_pressed()[0]
        b = pygame.mouse.get_pressed()[2]
        return a, b

    @property
    def have_clic(self) -> tuple[bool, bool]:
        time = pygame.time.get_ticks()
        if time - self.last_clic < 250:
            return False, False
        a = False
        b = False
        for e in Data.events:
            if e.type == pygame.MOUSEBUTTONDOWN:
                if e.button == 1:
                    a = True
                elif e.button == 3:
                    b = True
        return a, b

    @property
    def had_clic(self) -> tuple[bool, bool]:
        a = False
        b = False
        for e in Data.events:
            if e.type == pygame.MOUSEBUTTONUP:
                if e.button == 1:
                    a = True
                elif e.button == 3:
                    b = True
        return a, b