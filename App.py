import pyxel
import random
import Class
import Police
import numpy as np

class App:
    def __init__(self):
        pyxel.init(256, 256, title = "2048", fps = 60, quit_key = pyxel.KEY_ESCAPE)
        pyxel.load("Assemblage.pyxres")

        self.board = Class.Board()
        self.board_tiles_construction = [[Class.Board.Tile(x, y) for x in range(4)] for y in range(4)]
        self.board_separators_construction = [[Class.Board.Separator(True, x, y) for x in range(5)] for y in range(4)] + [[Class.Board.Separator(False, x, y) for x in range(4)] for y in range(5)]
        self.board_matrix = Class.Matrix()

        self.action = Class.Action()
        '''
        utilisé pour le test du code (temporaire)
        self.board_matrix[2,2] = Class.Tile(4)
        self.board_matrix[2,1] = Class.Tile(2)
        '''
        # De même qu'au dessus
        self.new_game()
        pyxel.run(self.update, self.draw)

    def new_game(self):
        self.board_matrix = Class.Matrix()


    def update(self):

        # Récupère l'action d'un joueur
        if self.action.set_action():
            self.board_matrix.move(self.action.get_action())

            (self.random_column, self.random_line) = (random.randint(0,3), random.randint(0,3))
            while self.board_matrix.matrix[self.random_column, self.random_line] != 0 : 
                """and (np.any(self.board_matrix == 0)))"""
                (self.random_column, self.random_line) = (random.randint(0,3), random.randint(0,3))
            self.board_matrix.matrix[self.random_column, self.random_line] = Class.Tile(random.choices([2, 4], weights = [80, 20], k = 1)[0])
                

        for column, line in np.ndindex(self.board_matrix.matrix.shape):
            if isinstance(self.board_matrix.matrix[column, line], Class.Tile):
                self.board_matrix.matrix[column, line].update(column, line, self.board_matrix.matrix[column, line].value)

    def draw(self):
        pyxel.cls(15)
        pyxel.mouse(True)

        for tile_row in self.board_tiles_construction:
            for tile in tile_row:
                tile.draw()

        for separator_row in self.board_separators_construction:
            for separator in separator_row:
                separator.draw()

        for column, line in np.ndindex(self.board_matrix.matrix.shape):
            if isinstance(self.board_matrix.matrix[column, line], Class.Tile):
                self.board_matrix.matrix[column, line].draw()

App()