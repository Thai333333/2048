import pyxel
import random
import Class
import numpy as np

class App:
    def __init__(self):
        pyxel.init(256, 256, title = "2048", fps = 60, quit_key = pyxel.KEY_ESCAPE)
        pyxel.load("Assemblage.pyxres")

        self.board = Class.board()
        self.board_tiles = [[Class.board.Tile(x, y) for x in range(4)] for y in range(4)]
        self.board_separators = [[Class.board.separator(True, x, y) for x in range(3)] for y in range(4)] + [[Class.board.separator(False, x, y) for x in range(4)] for y in range(3)]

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
        pyxel.cls(15)
        for tile_row in self.board_tiles:
            for tile in tile_row:
                tile.draw()

        for separator_row in self.board_separators:
            for separator in separator_row:
                separator.draw()

App()