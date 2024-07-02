import numpy as np
import itertools

class checkers:
    def __init__(self):
        self.board = self.init_board()
        self.can_goto = self.update_cangoto()


    def __str__(self) -> str:
        return str(self.board)

    def init_board(self):
        black = ['B', '', 'B', '', 'B', '', 'B', '', 'B']
        empty = ['', '', '', '', '', '', '', '']
        white = ['', 'W', '', 'W', '', 'W', '', 'W', '']
        return np.array([black[:-1], black[1:], black[:-1],empty, empty, white[:-1], white[1:], white[:-1]])

    def update_cangoto(self):
        self.mandatory = set()
        can_goto = []
        for row in range(0, 8):
            can_goto.append([])
            for col in range(0, 8):
                can_goto[row].append([])

                if self.board[row][col] != '':
                    color = self.board[row][col]
                    opp = {'W': ['B', 'BK'], 'B': ['W', 'WK'], 'WK': ['B', 'BK'], 'BK': ['W', 'WK']}
                    if color == 'B' or color == 'WK':
                        if col < 7 and row < 7 and self.board[row + 1][col + 1] == '':
                            can_goto[row][col].append((row + 1, col + 1))

                        elif col < 6 and row < 6 and (self.board[row + 1][col + 1] in opp[self.board[row][col]]) and self.board[row + 2][col + 2] == '':
                            can_goto[row][col].append((row + 2, col + 2))
                            self.mandatory.add((row,col))

                        if col > 0 and row < 7 and self.board[row + 1][col - 1] == '':
                            can_goto[row][col].append((row + 1, col - 1))

                        elif col > 1 and row < 6 and (self.board[row + 1][col - 1] in opp[self.board[row][col]]) and self.board[row + 2][col - 2] == '':
                            can_goto[row][col].append((row + 2, col - 2))
                            self.mandatory.add((row,col))


                    if color == 'W' or color == 'BK':
                        if col < 7 and row > 0 and self.board[row - 1][col + 1] == '':
                            can_goto[row][col].append((row - 1, col + 1))

                        elif col < 6 and row > 1 and (self.board[row - 1][col + 1] in opp[self.board[row][col]]) and self.board[row - 2][col + 2] == '':
                            can_goto[row][col].append((row - 2, col + 2))
                            self.mandatory.add((row,col))

                        if col > 0 and row > 0 and self.board[row - 1][col - 1] == '':
                            can_goto[row][col].append((row - 1, col - 1))

                        elif col > 1 and row > 1 and (self.board[row - 1][col - 1] in opp[self.board[row][col]]) and self.board[row - 2][col - 2] == '':
                            can_goto[row][col].append((row - 2, col - 2))
                            self.mandatory.add((row,col))
        return can_goto


obj = checkers()
print (obj)
for line in obj.can_goto:
    print (line)

