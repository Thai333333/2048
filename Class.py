import pyxel
import Police
import numpy as np
import random

class Action:
    def __init__(self) -> None:
        self.action = None

    def set_action(self) -> bool:
        if pyxel.btnp(pyxel.KEY_UP) or pyxel.btnp(pyxel.KEY_Z):
            self.action = "up"
            return True
        elif pyxel.btnp(pyxel.KEY_DOWN) or pyxel.btnp(pyxel.KEY_S):
            self.action = "down"
            return True
        elif pyxel.btnp(pyxel.KEY_LEFT) or pyxel.btnp(pyxel.KEY_Q):
            self.action = "left"
            return True
        elif pyxel.btnp(pyxel.KEY_RIGHT) or pyxel.btnp(pyxel.KEY_D):
            self.action = "right"
            return True
        else:
            return False

    def get_action(self) -> str:
        return self.action

class Board:

    class Tile:
        def __init__(self, numero_x, numero_y) -> None:
            self.width = 36
            self.height = 36
            self.color = 13
            self.numero_x = numero_x
            self.numero_y = numero_y

            self.x = 47 + 40 * self.numero_x
            self.y = 47 + 40 * self.numero_y

        def draw(self) -> None:
            pyxel.rect(self.x, self.y, self.width, self.height, self.color)

    class Separator:
        def __init__(self, vertical: bool, numero_x, numero_y) -> None:
            self.color = 7
            self.vertical = vertical
            self.numero_x = numero_x
            self.numero_y = numero_y

            if self.vertical:
                self.x = 43 +40 * self.numero_x
                self.y = 43 + 40 * self.numero_y
                self.width = 4
                self.height = 44
            else:
                self.x = 43 + 40 * self.numero_x
                self.y = 43 + 40 * self.numero_y
                self.width = 44
                self.height = 4

        def draw(self) -> None:
            pyxel.rect(self.x, self.y, self.width, self.height, self.color)

class Tile:
    def __init__(self, value = None) -> None:
        self.value = value
        self.size = 1
        self.x = 0
        self.y = 0
        self.texte = None

        self.colors = {
        2: (6,1),
        4: (7,1),
        8: (9,1),
        16: (10,2),
        32: (11,2),
        64: (12,2),
        128: (14,3),
        256: (13,3),
        512: (15,3),
        1024: (3,4),
        2048: (8,4),
        4096: (5,4),
        8192: (1,5),
        16384: (2,5),
        32768: (4,5),
        65536: (6,5),
        131072: (14,6),
    }

    def update(self, index_x, index_y, value: int) -> None:
        self.index_x = index_x
        self.index_y = index_y
        self.value = value

        self.x = 48 + 40 * self.index_x
        self.y = 48 + 40 * self.index_y
        self.color, self.size = self.colors.get(value, 0)
        

        if self.size == 1:
            self.texte = Police.PoliceBitmap(self.x + 12, self.y + 8, str(self.value), 0, 2)
        elif self.size == 2:
            self.texte = Police.PoliceBitmap(self.x + 3, self.y + 8, str(self.value), 0, 2)
        elif self.size == 3:
            self.texte = Police.PoliceBitmap(self.x + 2, self.y + 10, str(self.value), 0, 1)
        elif self.size == 4:
            self.texte = Police.PoliceBitmap(self.x + 1, self.y + 10, str(self.value), 0, 1)
        elif self.size == 5:
            self.texte = Police.PoliceBitmap(self.x, self.y, str(self.value), 0, 1, taille=10)
        elif self.size == 6:
            self.texte = Police.PoliceBitmap(self.x, self.y, str(self.value), 0, 1, taille=8)

        if self.size >= 5:
            largeur_texte = sum(self.texte.glyphes[caractere][4] for caractere in str(self.value))
            self.texte.position_x = self.x + (34 - largeur_texte) // 2
            self.texte.position_y = self.y + (34 - self.texte.hauteur_ligne) // 2

    def draw(self) -> None:
        pyxel.rect(self.x, self.y, 34, 34, self.color)
        self.texte.draw()

class Matrix:
    def __init__(self) -> None:
        self.matrix = np.zeros((4,4), dtype = Tile)
        self.matrix[random.randint(0,3), random.randint(0,3)] = Tile(random.choice([2,4]))
        self.matrix_operation = self.matrix

    def move(self, action) -> None:
        # Rotation de la matrice pour le calcul
        if action == "left":
            self.matrix = np.rot90(self.matrix, k = 1)
        if action == "right":
            self.matrix = np.rot90(self.matrix, k = -1)
        if action == "down":
            self.matrix = np.rot90(self.matrix, k = 2)

        # Calcul de déplacement et de fusion
        for column, line in np.ndindex(self.matrix.shape):
            if self.matrix[column, line] == 0:
                for i in range(line,3):
                    if isinstance(self.matrix[column, i+1], Tile):
                        self.matrix[column, line] = self.matrix[column, i+1]
                        self.matrix[column, i+1] = 0
                        break
            if isinstance(self.matrix[column, line], Tile):
                for i in range(line,3):
                    if isinstance(self.matrix[column, i+1], Tile):
                        if self.matrix[column, line].value == self.matrix[column, i+1].value:
                            self.matrix[column, line] = Tile(self.matrix[column, line].value * 2)
                            self.matrix[column, i+1] = 0
                        break

        # Rétablissement de la matrice
        if action == "left":
            self.matrix = np.rot90(self.matrix, k = -1)
        if action == "right":
            self.matrix = np.rot90(self.matrix, k = 1)
        if action == "down":
            self.matrix = np.rot90(self.matrix, k = -2)

    def update_tiles(self) -> None:
        for column, line in np.ndindex(self.matrix.shape):
            if isinstance(self.matrix[column, line], Tile):
                self.matrix[column, line].update(column, line, self.matrix[column, line].value)

    def is_playable(self) -> bool:
        if not np.any(self.matrix == 0):
            for column, line in np.ndindex(self.matrix.shape):
                if isinstance(self.matrix[column, line], Tile):
                    if isinstance(self.matrix[column + 1, line], Tile):
                        if self.matrix[column, line].value == self.matrix[column + 1, line].value:
                            break
                    if isinstance(self.matrix[column, line + 1], Tile):
                        if self.matrix[column, line].value == self.matrix[column, line + 1].value:
                            break