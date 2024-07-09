import numpy as np
import pygame
SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW
SPACE = 20
black = ['B', '', 'B', '', 'B', '', 'B', '', 'B']
empty = ['', '', '', '', '', '', '', '']
white = ['', 'W', '', 'W', '', 'W', '', 'W', '']
opp = {'W': ['B', 'P'], 'B': ['W', 'Y'], 'Y': ['B', 'P'], 'P': ['W', 'Y']}
color = {'W': "white", 'B': "blue", 'Y': "yellow", 'P': "purple"}

pygame.init()

class checkers:
    def __init__(self):
        self.running = True
        self.screen = pygame.display.set_mode((SIZE, SIZE))
        self.clock = pygame.time.Clock()
        self.mandatory = set()
        self.board = np.array([black[:-1], black[1:], black[:-1], empty, empty, white[:-1], white[1:], white[:-1]])
        self.current_player = (-1, -1)
        self.current_color = 'W'
        self.killed = False
        self.zigzag = False
        for row in range(0, 8):
            for col in range(0, 8):
                if (row + col) % 2 == 1:
                    pygame.draw.rect(self.screen, "white", (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
                else:
                    self.paint_green((row, col))
                    if self.board[row][col] == 'W':
                        pygame.draw.circle(self.screen, "white", ((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
                    elif self.board[row][col] == 'B':
                        pygame.draw.circle(self.screen, "blue", ((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
        self.can_goto = self.possible_moves()

    #########################################################################################################################################

    def paint_green(self, pos):
        pygame.draw.rect(self.screen, "black", (pos[1] * SQUARE_SIZE, pos[0] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

    ##########################################################################################################################################

    def possible_moves(self):
        def can_go_to(row, col):
            can_goto = []
            piece_color = self.board[row][col]
            if piece_color != 'W':
                if col < 7 and row < 7 and self.board[row + 1][col + 1] == '':
                    can_goto.append((row + 1, col + 1))
                elif col < 6 and row < 6 and (self.board[row + 1][col + 1] in opp[self.board[row][col]]) and self.board[row + 2][col + 2] == '':
                    can_goto.append((row + 2, col + 2))
                    self.mandatory.add((row, col))
                if col > 0 and row < 7 and self.board[row + 1][col - 1] == '':
                    can_goto.append((row + 1, col - 1))
                elif col > 1 and row < 6 and (self.board[row + 1][col - 1] in opp[self.board[row][col]]) and self.board[row + 2][col - 2] == '':
                    can_goto.append((row + 2, col - 2))
                    self.mandatory.add((row, col))

            if piece_color != 'B':
                if col < 7 and row > 0 and self.board[row - 1][col + 1] == '':
                    can_goto.append((row - 1, col + 1))
                elif col < 6 and row > 1 and (self.board[row - 1][col + 1] in opp[self.board[row][col]]) and self.board[row - 2][col + 2] == '':
                    can_goto.append((row - 2, col + 2))
                    self.mandatory.add((row, col))
                if col > 0 and row > 0 and self.board[row - 1][col - 1] == '':
                    can_goto.append((row - 1, col - 1))
                elif col > 1 and row > 1 and (self.board[row - 1][col - 1] in opp[self.board[row][col]]) and self.board[row - 2][col - 2] == '':
                    can_goto.append((row - 2, col - 2))
                    self.mandatory.add((row, col))
            return can_goto

        self.mandatory = set()
        can_goto_list = []
        # if zigzag possible, current players can goto positions
        if self.killed:
            current_cangoto = can_go_to(self.current_player[0], self.current_player[1])
            if len(self.mandatory) != 0:
                for row in range(8):
                    can_goto_list.append([])
                    for col in range(8):
                        can_goto_list[row].append([])
                        if row == self.current_player[0] and col == self.current_player[1]:
                            can_goto_list[row][col] = (current_cangoto)
                self.zigzag = True
        # if zigzag not possible, next colors can goto positions
        if (not self.killed) or (not len(self.mandatory)):
            self.zigzag = False
            for row in range(0, 8):
                can_goto_list.append([])
                for col in range(0, 8):
                    can_goto_list[row].append([])
                    if self.board[row][col] in opp[self.current_color]:
                        can_goto_list[row][col] = can_go_to(row, col)
        return can_goto_list

    ########################################################################################################################################

    def game_end(self):
        if ('W' not in self.board and 'Y' not in self.board) or ('B' not in self.board and 'P' not in self.board) or len(self.can_goto) == 0:
            self.running = False
            print(f"GAME WON BY : {self.current_color}")

    ########################################################################################################################################

    def move(self, pos1, pos2):
        if  pos2 is None:  # Ensure the destination is empty
            return False
        
        if len(self.mandatory) != 0 and (pos1 not in self.mandatory or (abs(pos1[0] - pos2[0]) != 2 and abs(pos1[1] - pos2[1]) != 2)):
            return
        print(pos1, pos2)

        if pos1 is not None and pos2 in self.can_goto[pos1[0]][pos1[1]]:
            self.current_color = self.board[pos1[0]][pos1[1]]

            def swap(pos1, pos2):
                if pos2[0] in (0, 7) and self.board[pos1[0]][pos1[1]] == 'W':
                    self.board[pos1[0], pos1[1]] = 'Y'
                elif pos2[0] in (0, 7) and self.board[pos1[0]][pos1[1]] == 'B':
                    self.board[pos1[0], pos1[1]] = 'P'

                self.board[pos2[0]][pos2[1]], self.board[pos1[0]][pos1[1]] = self.board[pos1[0]][pos1[1]], ''
                self.current_player = pos2

                self.paint_green(pos1)
                pygame.draw.circle(self.screen, color[self.board[pos2[0]][pos2[1]]], ((pos2[1] * SQUARE_SIZE) + SQUARE_SIZE // 2, (pos2[0] * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)

            if abs(pos1[0] - pos2[0]) == 1 and abs(pos1[1] - pos2[1]) == 1:
                self.killed = False
                swap(pos1, pos2)

            elif abs(pos1[0] - pos2[0]) == 2 and abs(pos1[1] - pos2[1]) == 2:
                self.killed = True
                swap(pos1, pos2)
                self.paint_green(((pos1[0] + pos2[0]) // 2, (pos1[1] + pos2[1]) // 2))
                self.board[(pos1[0] + pos2[0]) // 2][(pos1[1] + pos2[1]) // 2] = ''

            self.can_goto = self.possible_moves()
            if self.game_end():
                self.running = False

    #######################################################################################################################################

    def evaluate_board(self) -> int:
        score = 0
        good_pos = 50
        capture = 70
        piece_score = 100
        king_score = 200
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece == 'W':
                    score += piece_score
                elif piece == 'B':
                    score -= piece_score
                elif piece == 'Y':
                    score += king_score
                elif piece == 'P':
                    score -= king_score
                if piece != '':
                    if (row, col) in [(0, 0), (0, 7), (7, 0), (7, 7)]:
                        if piece == 'W' or piece == 'Y':
                            score += good_pos
                        elif piece == 'B' or piece == 'P':
                            score -= good_pos

                    capture_moves = self.can_goto[row][col]
                    if capture_moves:
                        for move in capture_moves:
                            if abs(move[0] - row) == 2 and abs(move[1] - col) == 2:
                                if piece == 'W' or piece == 'Y':
                                    score += capture
                                elif piece == 'B' or piece == 'P':
                                    score -= capture

        return score

    #######################################################################################################################################

    def minimax(self, depth, maximizing_player, alpha=-float('inf'), beta=float('inf')):
        if depth == 0 or self.game_end():
            return self.evaluate_board(), None, None

        best_move = None
        if maximizing_player:
            max_eval = -float('inf')
            for row in range(8):
                for col in range(8):
                    if self.board[row][col] in ('W', 'Y'):
                        for move in self.can_goto[row][col]:
                            new_board = checkers()
                            new_board.board = self.board.copy()
                            new_board.move((row, col), move)
                            eval, _, _ = new_board.minimax(depth - 1, False, alpha, beta)
                            if eval > max_eval:
                                max_eval = eval
                                best_move = (row, col), move
                            alpha = max(alpha, eval)
                            if beta <= alpha:
                                break
            return max_eval, best_move[0], best_move[1]
        else:
            min_eval = float('inf')
            for row in range(8):
                for col in range(8):
                    if self.board[row][col] in ('B', 'P'):
                        for move in self.can_goto[row][col]:
                            new_board = checkers()
                            new_board.board = self.board.copy()
                            new_board.move((row, col), move)
                            eval, _, _ = new_board.minimax(depth - 1, True, alpha, beta)
                            if eval < min_eval:
                                min_eval = eval
                                best_move = (row, col), move
                            beta = min(beta, eval)
                            if beta <= alpha:
                                break
            return min_eval, best_move[0], best_move[1]

    #######################################################################################################################################

    def make_ai_move(self, depth):
        _, move_from, move_to = self.minimax(depth, True)
        if move_from and move_to:
            self.move(move_from, move_to)

    #######################################################################################################################################

    def gameloop(self):
        selected = False
        pos1 = None
        while self.running:
            self.clock.tick(60)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    row, col = event.pos[1] // SQUARE_SIZE, event.pos[0] // SQUARE_SIZE
                    pos2 = (row, col)
                    if not selected and self.board[row][col] != '':
                        pos1 = pos2
                        selected = True
                    elif selected:
                        self.move(pos1, pos2)
                        selected = False

            if self.current_color in ('B', 'P'):
                self.make_ai_move(1)  # You can adjust the depth as needed but
				                      # higher depth giving more fluuctuations for now


            pygame.display.flip()

        pygame.quit()

game = checkers()
game.gameloop()
