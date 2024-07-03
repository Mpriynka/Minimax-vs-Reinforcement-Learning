import pygame

SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW
SPACE = 20
pygame.init()

class Pos:
    def __init__(self):
        self.running = True
        self.screen = pygame.display.set_mode((SIZE, SIZE))
        self.clock = pygame.time.Clock()
        self.pos = [[0 for _ in range(COL)] for _ in range(ROW)]
        self.turn = 1  # Start with player 1
        self.selected_piece = None
        self.possible_moves = []
        self.assign_positions()

    def assign_positions(self):
        for row in range(ROW):
            for col in range(COL):
                if (row + col) % 2:
                    if row < 3:
                        self.pos[row][col] = -1  # Black pieces
                    elif row > 4:
                        self.pos[row][col] = 1  # Red pieces

    def create(self):
        light_color = (245, 222, 179)  # Beige
        dark_color = (139, 69, 19)  # Brown
        red_color = (255, 0, 0)  # Red
        black_color = (0, 0, 0)  # Black
        king_color = (255, 215, 0)  # Gold for kings
        
        for row in range(ROW):
            for col in range(COL):
                color = light_color if (row + col) % 2 == 0 else dark_color
                pygame.draw.rect(self.screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
                if self.pos[row][col] == -1:
                    pygame.draw.circle(self.screen, black_color, ((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
                elif self.pos[row][col] == 1:
                    pygame.draw.circle(self.screen, red_color, ((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
                elif self.pos[row][col] == 2:
                    pygame.draw.circle(self.screen, black_color, ((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
                    pygame.draw.circle(self.screen, king_color, ((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 4 - SPACE)
                elif self.pos[row][col] == 3:
                    pygame.draw.circle(self.screen, red_color, ((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
                    pygame.draw.circle(self.screen, king_color, ((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 4 - SPACE)

        if self.selected_piece:
            row, col = self.selected_piece
            pygame.draw.rect(self.screen, "red", (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 3)
            for move in self.possible_moves:
                pygame.draw.rect(self.screen, "blue", (move[1] * SQUARE_SIZE, move[0] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 3)

    def update_cangoto(self):
        mandatory = set()
        can_goto = []
        for row in range(0, 8):
            can_goto.append([])
            for col in range(0, 8):
                can_goto[row].append([])
                if self.pos[row][col] != 0:
                    color = self.pos[row][col]
                    opp = {1: [-1, 2], -1: [1, 3], 2: [1,3], 3:[-1,2]}
                    if color != 1:
                        if col < 7 and row < 7 and self.pos[row + 1][col + 1] == 0:
                            can_goto[row][col].append((row + 1, col + 1))

                        elif col < 6 and row < 6 and (self.pos[row + 1][col + 1] in opp[self.pos[row][col]]) and self.pos[row + 2][col + 2] == 0:
                            can_goto[row][col].append((row + 2, col + 2))
                            mandatory.add((row,col))

                        if col > 0 and row < 7 and self.pos[row + 1][col - 1] == 0:
                            can_goto[row][col].append((row + 1, col - 1))

                        elif col > 1 and row < 6 and (self.pos[row + 1][col - 1] in opp[self.pos[row][col]]) and self.pos[row + 2][col - 2] == 0:
                            can_goto[row][col].append((row + 2, col - 2))
                            mandatory.add((row,col))

                    if color != -1:
                        if col < 7 and row > 0 and self.pos[row - 1][col + 1] == 0:
                            can_goto[row][col].append((row - 1, col + 1))

                        elif col < 6 and row > 1 and (self.pos[row - 1][col + 1] in opp[self.pos[row][col]]) and self.pos[row - 2][col + 2] == 0:
                            can_goto[row][col].append((row - 2, col + 2))
                            mandatory.add((row,col))

                        if col > 0 and row > 0 and self.pos[row - 1][col - 1] == 0:
                            can_goto[row][col].append((row - 1, col - 1))

                        elif col > 1 and row > 1 and (self.pos[row - 1][col - 1] in opp[self.pos[row][col]]) and self.pos[row - 2][col - 2] == 0:
                            can_goto[row][col].append((row - 2, col - 2))
                            mandatory.add((row,col))
        return can_goto, mandatory

    def move_piece(self, start, end):
        start_row, start_col = start
        end_row, end_col = end
        all_possible_moves, mandatory_moves = self.update_cangoto()
        possible_moves = all_possible_moves[start_row][start_col]

        def swap(pos1, pos2):
            self.pos[pos2[0]][pos2[1]] = self.pos[pos1[0]][pos1[1]]
            self.pos[pos1[0]][pos1[1]] = 0

        print(possible_moves)
        print(mandatory_moves)

        if end not in possible_moves:
            return False

        elif len(mandatory_moves) != 0 and (start not in mandatory_moves):
            return False

        else:
            if abs(start_col - end_col) == 1 and abs(start_row - end_row) == 1:
                swap(start, end)

            elif abs(end_col - start_col) == 2 and abs(end_row - start_row) == 2:
                capture_row = (start_row + end_row) // 2
                capture_col = (start_col + end_col) // 2
                self.pos[capture_row][capture_col] = 0
                swap(start, end)

        if (self.pos[end_row][end_col] == 1 and end_row == 0):
            self.pos[end_row][end_col] = 3

        elif (self.pos[end_row][end_col] == -1 and end_row == 7):
            self.pos[end_row][end_col] = 2

        self.check_end_game()

        return True

    def check_end_game(self):
        player1_pieces = sum(row.count(1) + row.count(3) for row in self.pos)
        player2_pieces = sum(row.count(-1) + row.count(2) for row in self.pos)

        player1_moves = self.get_all_moves(1) + self.get_all_moves(3)
        player2_moves = self.get_all_moves(-1) + self.get_all_moves(2)

        if player1_pieces == 0 or len(player1_moves) == 0:
            print("Player 2 wins!")
            self.running = False
        elif player2_pieces == 0 or len(player2_moves) == 0:
            print("Player 1 wins!")
            self.running = False

    \\ def get_all_moves(self, piece):
    \\    all_moves = []
    \\    for row in range(ROW):
    \\        for col in range(COL):
    \\            if self.pos[row][col] == piece:
    \\                can_goto, _ = self.update_cangoto()
    \\               all_moves.extend(can_goto[row][col])
    \\    return all_moves

    def execute(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    row, col = y // SQUARE_SIZE, x // SQUARE_SIZE
                    if self.selected_piece is None:
                        if self.pos[row][col] != 0 and self.pos[row][col] * self.turn > 0:
                            self.selected_piece = (row, col)
                            self.possible_moves = self.update_cangoto()[0][row][col]
                    else:
                        if self.move_piece(self.selected_piece, (row, col)):
                            self.turn *= -1
                            self.selected_piece = None
                            self.possible_moves = []
                        else:
                            self.selected_piece = None
                            self.possible_moves = []
            self.create()
            pygame.display.flip()
            self.clock.tick(60)
        pygame.quit()

game = Pos()
game.execute()
