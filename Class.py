import pyxel
import Police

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
        self.x = 0
        self.y = 0
        self.texte = None

        self.colors = {
        2: 6,
        4: 7,
        8: 9,
        16: 10,
        32: 11,
        64: 12,
        128: 14,
        256: 13,
        512: 15,
        1024: 3,
        2048: 8,
        4096: 5,
        8192: 1,
        16384: 2,
        32768: 4,
        65536: 6,
        131072: 14,
    }

    def update(self, index_x, index_y, value: int) -> None:
        self.index_x = index_x
        self.index_y = index_y
        self.value = value

        self.x = 48 + 40 * self.index_x
        self.y = 48 + 40 * self.index_y
        self.color = self.colors.get(value, 0)
        self.texte = Police.PoliceBitmap(self.x + 12, self.y + 8, str(self.value), 0, 2)

    def up(self,):
        pass

    def draw(self) -> None:
        pyxel.rect(self.x, self.y, 34, 34, self.color)
        self.texte.draw()