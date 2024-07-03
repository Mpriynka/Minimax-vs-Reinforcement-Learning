import numpy as np
import pygame
SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW
SPACE = 20
black = ['B', '', 'B', '', 'B', '', 'B', '', 'B']
empty = ['', '', '', '', '', '', '', '']
white = ['', 'W', '', 'W', '', 'W', '', 'W', '']
pygame.init()

class checkers:
    def __init__(self):
        self.running = True
        self.screen = pygame.display.set_mode((SIZE, SIZE))
        self.clock = pygame.time.Clock()
        self.mandatory = set()
        self.turn = 'W'
        self.board = np.array([black[:-1], black[1:], black[:-1],empty, empty, white[:-1], white[1:], white[:-1]])
        for row in range(0, 8):
            for col in range(0, 8):
                if (row + col) % 2 == 1:
                    pygame.draw.rect(self.screen, "white", (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
                else:
                    pygame.draw.rect(self.screen, "green", (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
                    if self.board[row][col] == 'W':
                        pygame.draw.circle(self.screen, "white",((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
                    elif self.board[row][col] == 'B':
                        pygame.draw.circle(self.screen, "red",((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
        self.can_goto = self.update_cangoto()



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
                    if color != 'W':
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


                    if color != 'B':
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




    def move(self, pos1, pos2):
        if len(self.mandatory) != 0 and (pos1 not in self.mandatory or (abs(pos1[0] - pos2[0]) != 2 and abs(pos1[1] - pos2[1]) != 2)):
            return False

        print (pos1, pos2)

        if pos2 in self.can_goto[pos1[0]][pos1[1]]:
            pygame.draw.rect(self.screen, "purple", (pos1[1] * SQUARE_SIZE, pos1[0] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

            def swap(pos1, pos2):
                pygame.draw.rect(self.screen, "green", (pos1[1] * SQUARE_SIZE, pos1[0] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

                if self.board[pos1[0]][pos1[1]] == 'W':
                    pygame.draw.circle(self.screen, "white",((pos2[1] * SQUARE_SIZE) + SQUARE_SIZE // 2, (pos2[0] * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
                else:
                    pygame.draw.circle(self.screen, "red",((pos2[1] * SQUARE_SIZE) + SQUARE_SIZE // 2, (pos2[0] * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)

                self.board[pos1[0]][pos1[1]], self.board[pos2[0]][pos2[1]] = self.board[pos2[0]][pos2[1]], self.board[pos1[0]][pos1[1]]

            if abs(pos1[0] - pos2[0]) == 1 and abs(pos1[1] - pos2[1]) == 1:
                swap(pos1, pos2)

            elif abs(pos1[0] - pos2[0]) == 2 and abs(pos1[1] - pos2[1]) == 2:
                 swap(pos1, pos2)
                 pygame.draw.rect(self.screen, "green", ( ((pos1[1] + pos2[1]) // 2) * SQUARE_SIZE, ((pos1[0] + pos2[0]) // 2) * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
                 self.board[(pos1[0] + pos2[0]) // 2][(pos1[1] + pos2[1]) // 2] = ''

            else:
                 return False


            if self.turn == 'W':
               self.turn = 'B'
            else:
               self.turn = 'W'

            self.can_goto = self.update_cangoto()






    def execute(self):
        selected_piece = None
        while self.running:
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    self.running = False

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    row, col = y // SQUARE_SIZE , x // SQUARE_SIZE
                    if selected_piece is None and self.board[row][col] != '' and self.board[row][col] == self.turn:
                        selected_piece = (row, col)
                    else:
                        self.move(selected_piece, (row, col))
                        selected_piece = None
                pygame.display.flip()
                self.clock.tick(60)


obj = checkers()
#obj.execute()
#obj.move((2,0), (3,1))
obj.execute()
