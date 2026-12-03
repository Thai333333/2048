import pyxel

class Action:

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

class board:

    class Tile:
        def __init__(self, numero_x, numero_y):
            self.width = 27
            self.height = 27
            self.color = 15
            self.numero_x = numero_x
            self.numero_y = numero_y

            self.x = 0 * self.numero_x
            self.y = 0 * self.numero_y

        def draw(self):
            pyxel.rect(self.x, self.y, self.width, self.height, self.color)

    class separator:
        def __init__(self, vertical: bool, numero_x, numero_y):
            self.color = 7
            self.vertical = vertical
            self.numero_x = numero_x
            self.numero_y = numero_y

            if self.vertical:
                self.x = 0 * self.numero_x
                self.y = 0 * self.numero_y
                self.width = 3
                self.height = 27
            else:
                self.x = 0 * self.numero_x
                self.y = 0 * self.numero_y
                self.width = 27
                self.height = 3

        def draw(self):
            pyxel.rect(self.x, self.y, self.width, self.height, self.color)