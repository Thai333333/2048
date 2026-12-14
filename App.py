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
        self.board_matrix = np.zeros((4,4), dtype = Class.Tile)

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
        self.board_matrix = np.zeros((4,4), dtype = Class.Tile)
        self.board_matrix[random.randint(0,3), random.randint(0,3)] = Class.Tile(random.choice([2,4]))


    def update(self):
        if self.action.set_action():

            if self.action.get_action() == "up":
                for line in range(0,4):
                    for column in range(0,4):
                        if self.board_matrix[column, line] == 0:
                            for i in range(line,3):
                                if isinstance(self.board_matrix[column, i+1], Class.Tile):
                                    self.board_matrix[column, line] = self.board_matrix[column, i+1]
                                    self.board_matrix[column, i+1] = 0
                                    break
                        if isinstance(self.board_matrix[column, line], Class.Tile):
                            for i in range(line,3):
                                if isinstance(self.board_matrix[column, i+1], Class.Tile):
                                    if self.board_matrix[column, line].value == self.board_matrix[column, i+1].value:
                                        self.board_matrix[column, line] = Class.Tile(self.board_matrix[column, line].value * 2)
                                        self.board_matrix[column, i+1] = 0
                                    break
                    
            elif self.action.get_action() == "down":
                for line in range(3,-1,-1):
                    for column in range(3,-1,-1):
                        if self.board_matrix[column, line] == 0:
                            for i in range(line,0,-1):
                                if isinstance(self.board_matrix[column, i-1], Class.Tile):
                                    self.board_matrix[column, line] = self.board_matrix[column, i-1]
                                    self.board_matrix[column, i-1] = 0
                                    break
                        if isinstance(self.board_matrix[column, line], Class.Tile):
                            for i in range(line,0,-1):
                                if isinstance(self.board_matrix[column, i-1], Class.Tile):
                                    if self.board_matrix[column, line].value == self.board_matrix[column, i-1].value:
                                        self.board_matrix[column, line] = Class.Tile(self.board_matrix[column, line].value * 2)
                                        self.board_matrix[column, i-1] = 0
                                    break

            elif self.action.get_action() == "left":
                for column in range(0,4):
                    for line in range(0,4):
                        if self.board_matrix[column, line] == 0:
                            for i in range(column, 3):
                                if isinstance(self.board_matrix[i+1, line], Class.Tile):
                                    self.board_matrix[column, line] = self.board_matrix[i+1, line]
                                    self.board_matrix[i+1, line] = 0
                                    break
                        if isinstance(self.board_matrix[column, line], Class.Tile):
                            for i in range(column, 3):
                                if isinstance(self.board_matrix[i+1, line], Class.Tile):
                                    if self.board_matrix[column, line].value == self.board_matrix[i+1, line].value:
                                        self.board_matrix[column, line] = Class.Tile(self.board_matrix[column, line].value * 2)
                                        self.board_matrix[i+1, line] = 0
            elif self.action.get_action() == "right":
                for column in range(3, -1, -1):
                    for line in range(3, -1, -1):
                        if self.board_matrix[column, line] == 0:
                            for i in range(column, 0, -1):
                                if isinstance(self.board_matrix[i-1, line], Class.Tile):
                                    self.board_matrix[column, line] = self.board_matrix[i-1, line]
                                    self.board_matrix[i-1, line] = 0
                                    break
                        if isinstance(self.board_matrix[column, line], Class.Tile):
                            for i in range(column, 0, -1):
                                if isinstance(self.board_matrix[i-1, line], Class.Tile):
                                    if self.board_matrix[column, line].value == self.board_matrix[i-1, line].value:
                                        self.board_matrix[column, line] = Class.Tile(self.board_matrix[column, line].value * 2)
                                        self.board_matrix[i-1, line] = 0

            (self.random_column, self.random_line) = (random.randint(0,3), random.randint(0,3))
            while self.board_matrix[self.random_column, self.random_line] != 0 : 
                """and (np.any(self.board_matrix == 0)))"""
                (self.random_column, self.random_line) = (random.randint(0,3), random.randint(0,3))
            self.board_matrix[self.random_column, self.random_line] = Class.Tile(random.choices([2, 4], weights = [75, 25], k = 1)[0])
                

        for column, line in np.ndindex(self.board_matrix.shape):
            if isinstance(self.board_matrix[column, line], Class.Tile):
                self.board_matrix[column, line].update(column, line, self.board_matrix[column, line].value)

    def draw(self):
        pyxel.cls(15)
        pyxel.mouse(True)

        for tile_row in self.board_tiles_construction:
            for tile in tile_row:
                tile.draw()

        for separator_row in self.board_separators_construction:
            for separator in separator_row:
                separator.draw()

        for column, line in np.ndindex(self.board_matrix.shape):
            if isinstance(self.board_matrix[column, line], Class.Tile):
                self.board_matrix[column, line].draw()

App()