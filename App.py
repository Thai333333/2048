import pyxel
import random
import Class
import numpy as np

class App:
    def __init__(self):
        pyxel.init(256, 256, title = "2048", fps = 60, quit_key = pyxel.KEY_ESCAPE)
        pyxel.load("Assemblage.pyxres")

        self.board = Class.Board()
        self.board_tiles_construction = [[Class.Board.Tile(x, y) for x in range(4)] for y in range(4)]
        self.board_separators_construction = [[Class.Board.Separator(True, x, y) for x in range(5)] for y in range(4)] + [[Class.Board.Separator(False, x, y) for x in range(4)] for y in range(5)]
        self.board_matrix = np.zeros((4,4), dtype = Class.Tile)

        self.action = Class.Action()
        #self.board_matrix[0,0] = Class.Tile(2)
        self.board_matrix[0,1] = Class.Tile(2)

        pyxel.run(self.update, self.draw)

    def new_game(self):
        self.board_matrix = np.zeros((4,4), dtype = Class.Tile)
        self.board_matrix[random.randint(0,3), random.randint(0,3)] = Class.Tile(random.choice([2,4]))


    def update(self):
        for ligne, colonne in np.ndindex(self.board_matrix.shape):
            if isinstance(self.board_matrix[ligne, colonne], Class.Tile):
                self.board_matrix[ligne, colonne].update(ligne, colonne, self.board_matrix[ligne, colonne].value)

        if self.action.set_action():

            if self.action.get_action() == "up":
                for ligne, colonne in np.ndindex(self.board_matrix.shape):
                    if self.board_matrix[ligne, colonne] == 0:
                        for i in range(3-ligne):
                            if isinstance(self.board_matrix[i+1, colonne], Class.Tile):
                                print(True)
                                self.board_matrix[ligne, colonne] = self.board_matrix[i+1, colonne]
                                self.board_matrix[i+1, colonne] = None
                                break
                    elif isinstance(self.board_matrix[ligne, colonne], Class.Tile):
                        for i in range(3-ligne):
                            if isinstance(self.board_matrix[i+1, colonne], Class.Tile):
                                print(True)
                                if self.board_matrix[ligne, colonne].value == self.board_matrix[i+1, colonne].value:
                                    self.board_matrix[ligne, colonne] = Class.Tile(self.board_matrix[ligne, colonne].value * 2)
                                    self.board_matrix[i+1, colonne] = None
                                    break
                    
            elif self.action.get_action() == "down":
                pass   
            elif self.action.get_action() == "left":
                pass
            elif self.action.get_action() == "right":
                pass

    def draw(self):
        pyxel.cls(15)
        pyxel.mouse(True)

        for tile_row in self.board_tiles_construction:
            for tile in tile_row:
                tile.draw()

        for separator_row in self.board_separators_construction:
            for separator in separator_row:
                separator.draw()

        for ligne, colonne in np.ndindex(self.board_matrix.shape):
            if isinstance(self.board_matrix[ligne, colonne], Class.Tile):
                self.board_matrix[ligne, colonne].draw()

App()