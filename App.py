import pyxel
import random
import Class
import numpy as np

class App:
    def __init__(self):
        pyxel.init(256, 256, title = "2048", fps = 60, quit_key = pyxel.KEY_ESCAPE)
        pyxel.load("Assembblage.pyxres")

        pyxel.run(self.update, self.draw)

    def update(self):
        if Class.Action.set_action(self):
            if Class.Action.get_action(self) == "up":
                pass
            elif Class.Action.get_action(self) == "down":
                pass   
            elif Class.Action.get_action(self) == "left":
                pass
            elif Class.Action.get_action(self) == "right":
                pass

    def draw(self):
        pass