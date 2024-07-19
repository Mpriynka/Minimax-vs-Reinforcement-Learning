import numpy as np
import pygame
import sys
import random

SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW
SPACE = 20
LIGHT_BROWN = (205, 133, 63)
DARK_BROWN = (139, 69, 19)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

pygame.init()

# Fonts
title_font = pygame.font.Font(None, 72)
button_font = pygame.font.Font(None, 36)

# Create the screen
screen = pygame.display.set_mode((SIZE, SIZE))
pygame.display.set_caption('Checkers Game')

# Checkers board setup
def draw_board():
    for row in range(ROW):
        for col in range(COL):
            color = LIGHT_BROWN if (row + col) % 2 == 0 else DARK_BROWN
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

# Function to display the home page with animation
def home_page(animation_step):
    screen.fill(BLACK)
    draw_board()

    # Draw animated checkers pieces
    row = 3  # Row for the moving piece
    start_col = 1
    end_col = 6
    piece_x = start_col * SQUARE_SIZE + (animation_step % ((end_col - start_col + 1) * SQUARE_SIZE))
    piece_y = row * SQUARE_SIZE + SQUARE_SIZE // 2
    pygame.draw.circle(screen, RED, (piece_x, piece_y), SQUARE_SIZE // 3)

    row = 4  # Row for the static piece
    col = 4
    piece_x = col * SQUARE_SIZE + SQUARE_SIZE // 2
    piece_y = row * SQUARE_SIZE + SQUARE_SIZE // 2
    pygame.draw.circle(screen, WHITE, (piece_x, piece_y), SQUARE_SIZE // 3)

    title_text = title_font.render('Welcome to Checkers Game', True, WHITE)
    screen.blit(title_text, (SIZE // 2 - title_text.get_width() // 2, SIZE // 4))

    rules_button = pygame.Rect(SIZE // 4, SIZE // 2, SIZE // 2, 50)
    play_button = pygame.Rect(SIZE // 4, SIZE // 2 + 100, SIZE // 2, 50)

    pygame.draw.rect(screen, LIGHT_BROWN, rules_button)
    pygame.draw.rect(screen, LIGHT_BROWN, play_button)

    rules_text = button_font.render('Click to see rules', True, BLACK)
    play_text = button_font.render('Play now', True, BLACK)

    screen.blit(rules_text, (rules_button.x + (rules_button.width - rules_text.get_width()) // 2,
                             rules_button.y + (rules_button.height - rules_text.get_height()) // 2))
    screen.blit(play_text, (play_button.x + (play_button.width - play_text.get_width()) // 2,
                            play_button.y + (play_button.height - play_text.get_height()) // 2))

    pygame.display.flip()

    return rules_button, play_button

# Function to display the game mode selection page
def game_mode_selection():
    screen.fill(BLACK)

    title_text = title_font.render('Select Game Mode', True, LIGHT_BROWN)
    screen.blit(title_text, (SIZE // 2 - title_text.get_width() // 2, SIZE // 4))

    player_button = pygame.Rect(SIZE // 4, SIZE // 2, SIZE // 2, 50)
    minimax_button = pygame.Rect(SIZE // 4, SIZE // 2 + 100, SIZE // 2, 50)
    rl_button = pygame.Rect(SIZE // 4, SIZE // 2 + 200, SIZE // 2, 50)

    pygame.draw.rect(screen, LIGHT_BROWN, player_button)
    pygame.draw.rect(screen, LIGHT_BROWN, minimax_button)
    pygame.draw.rect(screen, LIGHT_BROWN, rl_button)

    player_text = button_font.render('2 Player Game', True, BLACK)
    minimax_text = button_font.render('vs Minimax Bot', True, BLACK)
    rl_text = button_font.render('vs RL Bot', True, BLACK)

    screen.blit(player_text, (player_button.x + (player_button.width - player_text.get_width()) // 2,
                              player_button.y + (player_button.height - player_text.get_height()) // 2))
    screen.blit(minimax_text, (minimax_button.x + (minimax_button.width - minimax_text.get_width()) // 2,
                               minimax_button.y + (minimax_button.height - minimax_text.get_height()) // 2))
    screen.blit(rl_text, (rl_button.x + (rl_button.width - rl_text.get_width()) // 2,
                          rl_button.y + (rl_button.height - rl_text.get_height()) // 2))

    pygame.display.flip()

    return player_button, minimax_button, rl_button

# Function to display the rules page
def rules_page():
    screen.fill(BLACK)
    rules_text = [
        "Checkers Rules:",
        "1. The game is played on an 8x8 board.",
        "2. Each player starts with 12 pieces.",
        "3. Pieces move diagonally.",
        "4. Capture opponent's pieces by jumping over them.",
        "5. Win by capturing all opponent's pieces."
    ]

    for i, line in enumerate(rules_text):
        text = button_font.render(line, True, LIGHT_BROWN)
        screen.blit(text, (SIZE // 10, SIZE // 10 + i * 40))

    back_button = pygame.Rect(SIZE // 4, SIZE // 2 + 200, SIZE // 2, 50)
    pygame.draw.rect(screen, LIGHT_BROWN, back_button)

    back_text = button_font.render('Back to Home', True, BLACK)
    screen.blit(back_text, (back_button.x + (back_button.width - back_text.get_width()) // 2,
                            back_button.y + (back_button.height - back_text.get_height()) // 2))

    pygame.display.flip()

    return back_button

# Function to start the game (2-player version)
def start_game():
    game = checkers()
    game.execute()

# Checkers class for the 2-player game

# Final version of basic game code: King function implemented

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
color = {'W': "white", 'B': "red", 'Y': "yellow", 'P': "purple"}
pygame.init()

class checkers:
    def __init__(self):
        self.running = True
        self.screen = pygame.display.set_mode((SIZE, SIZE))
        self.clock = pygame.time.Clock()
        self.mandatory = set()
        self.board = np.array([black[:-1], black[1:], black[:-1],empty, empty, white[:-1], white[1:], white[:-1]])
        self.current_player = (-1, -1)
        self.current_color = 'W'
        self.killed = False
        for row in range(0, 8):
            for col in range(0, 8):
                if (row + col) % 2 == 1:
                    pygame.draw.rect(self.screen, "white", (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
                else:
                    self.paint_green((row, col))
                    if self.board[row][col] == 'W':
                        pygame.draw.circle(self.screen, "white",((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
                    elif self.board[row][col] == 'B':
                        pygame.draw.circle(self.screen, "red",((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
        self.can_goto = [[[],[],[],[],[],[],[],[]], [[],[],[],[],[],[],[],[]], [[(3, 1)], [], [(3, 1), (3, 3)], [], [(3, 3), (3, 5)], [], [(3, 5), (3, 7)], []], [[],[],[],[],[],[],[],[]], [[],[],[],[],[],[],[],[]], [[], [(4, 0), (4, 2)], [], [(4, 2), (4, 4)], [], [(4, 4), (4, 6)], [], [(4, 6)]] , [[],[],[],[],[],[],[],[]], [[],[],[],[],[],[],[],[]]]

#########################################################################################################################################
    def paint_green(self, pos):
        pygame.draw.rect(self.screen, "green", (pos[1] * SQUARE_SIZE, pos[0] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

##########################################################################################################################################

    def update_cangoto(self):
        def can_go_to(row, col):
            can_goto = []
            piece_color = self.board[row][col]
            if piece_color != 'W':
                if col < 7 and row < 7 and self.board[row + 1][col + 1] == '':
                    can_goto.append((row + 1, col + 1))

                elif col < 6 and row < 6 and (self.board[row + 1][col + 1] in opp[self.board[row][col]]) and self.board[row + 2][col + 2] == '':
                    can_goto.append((row + 2, col + 2))
                    self.mandatory.add((row,col))

                if col > 0 and row < 7 and self.board[row + 1][col - 1] == '':
                   can_goto.append((row + 1, col - 1))

                elif col > 1 and row < 6 and (self.board[row + 1][col - 1] in opp[self.board[row][col]]) and self.board[row + 2][col - 2] == '':
                   can_goto.append((row + 2, col - 2))
                   self.mandatory.add((row,col))

            if piece_color != 'B':
                if col < 7 and row > 0 and self.board[row - 1][col + 1] == '':
                    can_goto.append((row - 1, col + 1))

                elif col < 6 and row > 1 and (self.board[row - 1][col + 1] in opp[self.board[row][col]]) and self.board[row - 2][col + 2] == '':
                    can_goto.append((row - 2, col + 2))
                    self.mandatory.add((row,col))

                if col > 0 and row > 0 and self.board[row - 1][col - 1] == '':
                    can_goto.append((row - 1, col - 1))

                elif col > 1 and row > 1 and (self.board[row - 1][col - 1] in opp[self.board[row][col]]) and self.board[row - 2][col - 2] == '':
                    can_goto.append((row - 2, col - 2))
                    self.mandatory.add((row,col))

            return can_goto


        self.mandatory = set()
        can_goto_list = []

        if self.killed:
            current_cangoto = can_go_to(self.current_player[0], self.current_player[1])
            if len(self.mandatory) != 0:
                for row in range(8):
                    can_goto_list.append([])
                    for col in range(8):
                        can_goto_list[row].append([])
                        if row == self.current_player[0] and col == self.current_player[1]:
                            can_goto_list[row][col] = (current_cangoto)
        if (not self.killed) or (not len(self.mandatory)):
            for row in range(0, 8):
                can_goto_list.append([])
                for col in range(0, 8):
                    can_goto_list[row].append([])
                    if self.board[row][col] in opp[self.current_color]:
                        can_goto_list[row][col] = can_go_to(row, col)


        return can_goto_list


########################################################################################################################################

    def move(self, pos1, pos2):

        if len(self.mandatory) != 0 and (pos1 not in self.mandatory or (abs(pos1[0] - pos2[0]) != 2 and abs(pos1[1] - pos2[1]) != 2)):
            return
        print (pos1, pos2)

        if pos1 != None and pos2 in self.can_goto[pos1[0]][pos1[1]]:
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
                 self.paint_green( ((pos1[0] + pos2[0]) // 2, (pos1[1] + pos2[1]) // 2) )
                 self.board[(pos1[0] + pos2[0]) // 2][(pos1[1] + pos2[1]) // 2] = ''

            self.can_goto = self.update_cangoto()
            if self.game_end():
                self.running = False

########################################################################################################################################

    def game_end(self):
        if ('W' not in self.board and 'Y' not in self.board) or ('B' not in self.board and 'P' not in self.board) or len(self.can_goto) == 0:
            self.running = False
            print (f"GAME WON BY : {self.current_color}")


#######################################################################################################################################


    def execute(self):
        selected_piece = None
        while self.running:
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    self.running = False

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    row, col = y // SQUARE_SIZE , x // SQUARE_SIZE

                    if selected_piece is None and self.board[row][col] != '':
                        selected_piece = (row, col)

                    else:
                        self.current_player = selected_piece
                        self.move(selected_piece, (row, col))
                        selected_piece = None
                pygame.display.flip()
                self.clock.tick(60)

###################################################################################################################################


# Main loop
def main():
    home_page_open = True
    rules_open = False
    game_mode_open = False
    animation_step = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                if home_page_open:
                    if rules_button.collidepoint(mouse_pos):
                        home_page_open = False
                        rules_open = True
                    elif play_button.collidepoint(mouse_pos):
                        home_page_open = False
                        game_mode_open = True
                elif rules_open:
                    if back_button.collidepoint(mouse_pos):
                        rules_open = False
                        home_page_open = True
                elif game_mode_open:
                    if player_button.collidepoint(mouse_pos):
                        start_game()
                        game_mode_open = False
                        home_page_open = True
                    elif minimax_button.collidepoint(mouse_pos):
                        # Placeholder for minimax bot game mode
                        pass
                    elif rl_button.collidepoint(mouse_pos):
                        # Placeholder for reinforcement learning bot game mode
                        pass

        if home_page_open:
            rules_button, play_button = home_page(animation_step)
            animation_step += 20  # Adjust the speed of the animation by changing the increment value
        elif rules_open:
            back_button = rules_page()
        elif game_mode_open:
            player_button, minimax_button, rl_button = game_mode_selection()

# draw_animated_button(player_button, "2 Player Game", True)
#     draw_animated_button(minimax_button, "vs Minimax Bot", True)
#     draw_animated_button(rl_button, "vs RL Bot", True)
#     draw_animated_button(back_button, "Back to Home", True)

        pygame.display.update()

if __name__ == '__main__':
    main()
