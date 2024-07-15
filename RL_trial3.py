import numpy as np
import pygame
from copy import deepcopy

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


##############################################################################################################################

def evaluate_board (board) -> int:
    score = 0
    change_in_score = {'W': 100, 'B': -100, 'Y': 200, 'P': -200, '': 0}
    for row in range(8):
        for col in range(8):
            piece = board[row][col]
            score += change_in_score[piece]
            if (row >= 2 and row <= 5) and (col >= 2 and col <= 5):
                if (piece == 'W' or piece == 'Y'):
                    score += 50
                elif piece == 'B' or piece == 'P':
                    score -= 50
    return score

def minimax (board, killed, prev_player, current_player, depth :int, maximizing_player :bool):
    possible_pos1, zigzag, killed, game_over = update_possible_moves(board, killed, current_player)
    if depth == 0 or game_over:
        return evaluate_board(board), (prev_player, current_player)
    if maximizing_player:
        max_eval = -100000
        best_move = ((0,0), (0,0))
        for row in range(8):
            for col in range(8):
                possible_pos2 = possible_pos1[row][col]
                if len(possible_pos2) != 0:
                    pos1 = (row, col)
                    for pos2 in possible_pos2:
                        temp_board, killed = move_in_board(deepcopy(board), pos1, pos2)
                        evalu,_ = minimax(temp_board, killed, pos1,  pos2, depth - 1, False)
                        max_eval = max(max_eval, evalu)
                        if max_eval == evalu:
                            best_move = (pos1, pos2)
        return max_eval, best_move
    else:
        min_eval = 100000
        best_move = ((0,0), (0,0))
        for row in range(8):
            for col in range(8):
                possible_pos2 = possible_pos1[row][col]

                if len(possible_pos2) != 0:
                    pos1 = (row, col)
                    for pos2 in possible_pos2:
                        temp_board, killed = move_in_board(deepcopy(board), pos1, pos2)
                        evalu,_ = minimax(temp_board, killed,pos1,  pos2, depth - 1, True)
                        min_eval = min(min_eval, evalu)
                        if min_eval == evalu:
                            best_move = (pos1, pos2)
        return min_eval, best_move

################################################################################################################################

def update_possible_moves (board, killed, current_player):
    current_color, mandatory = board[current_player[0]][current_player[1]], set()

    def can_go_to(row, col):
        can_goto = []
        piece_color = board[row][col]
        if piece_color != 'W':
            if col < 7 and row < 7 and board[row + 1][col + 1] == '':
                can_goto.append((row + 1, col + 1))
            elif col < 6 and row < 6 and (board[row + 1][col + 1] in opp[board[row][col]]) and board[row + 2][col + 2] == '':
                can_goto.append((row + 2, col + 2))
                mandatory.add((row,col))
            if col > 0 and row < 7 and board[row + 1][col - 1] == '':
               can_goto.append((row + 1, col - 1))
            elif col > 1 and row < 6 and (board[row + 1][col - 1] in opp[board[row][col]]) and board[row + 2][col - 2] == '':
                can_goto.append((row + 2, col - 2))
                mandatory.add((row,col))

        if piece_color != 'B':
            if col < 7 and row > 0 and board[row - 1][col + 1] == '':
                can_goto.append((row - 1, col + 1))
            elif col < 6 and row > 1 and (board[row - 1][col + 1] in opp[board[row][col]]) and board[row - 2][col + 2] == '':
                can_goto.append((row - 2, col + 2))
                mandatory.add((row,col))
            if col > 0 and row > 0 and board[row - 1][col - 1] == '':
                can_goto.append((row - 1, col - 1))
            elif col > 1 and row > 1 and (board[row - 1][col - 1] in opp[board[row][col]]) and board[row - 2][col - 2] == '':
                can_goto.append((row - 2, col - 2))
                mandatory.add((row,col))
        return can_goto


    can_goto_list, zigzag, game_over = [], False, False
    # if zigzag possible, current players can goto positions
    if killed:
        current_cangoto = can_go_to(current_player[0], current_player[1])
        if len(mandatory) != 0:
            zigzag = True
            for row in range(8):
                can_goto_list.append([])
                for col in range(8):
                    can_goto_list[row].append([])
                    if row == current_player[0] and col == current_player[1]:
                        can_goto_list[row][col] = (current_cangoto)
    # if zigzag not possible, next colors can goto positions
    if (not killed) or len(mandatory) == 0:
        for row in range(0, 8):
            can_goto_list.append([])
            for col in range(0, 8):
                can_goto_list[row].append([])
                if board[row][col] in opp[current_color]:
                    can_goto_list[row][col] = can_go_to(row, col)
        if len(mandatory) != 0:
            killed = False
            for row in range(0, 8):
                for col in range(0, 8):
                    if (row, col) not in mandatory:
                        can_goto_list[row][col] = []
                    else:
                        pos1, remove = (row, col), set()
                        for pos2 in can_goto_list[row][col]:
                            if abs(pos1[0] - pos2[0]) != 2 or abs(pos1[1] - pos2[1]) != 2:
                                remove.add(pos2)
                        for pos2 in remove:
                            (can_goto_list[row][col]).remove(pos2)
    cannot_go_anywhere = len([True for ele in can_goto_list if ele == [[],[],[],[],[],[],[],[]]]) == 8
    if ('W' not in board and 'Y' not in board) or ('B' not in board and 'P' not in board) or cannot_go_anywhere:
        game_over = True

    return can_goto_list, zigzag, killed, game_over


    def valid_moves(board, killed, current_player):
        valid_moves = []
        can_goto_list, zigzag, killed, game_over = update_possible_moves(board, killed, current_player)
        for row in range(8):
            for col in range(8):
                if len(can_goto_list[row][col]) != 0:
                    for pos2 in can_goto_list[row][col]:
                        valid_moves.append(((row, col), pos2))
        return valid_moves

########################################################################################################################################

def move_in_board (board, pos1, pos2):
    current_color = board[pos1[0]][pos1[1]]
    killed = False
    def swap(pos1, pos2):
        if pos2[0] in (0, 7) and current_color == 'W':
            board[pos1[0], pos1[1]] = 'Y'
        elif pos2[0] in (0, 7) and current_color == 'B':
            board[pos1[0], pos1[1]] = 'P'
        board[pos2[0]][pos2[1]], board[pos1[0]][pos1[1]] = board[pos1[0]][pos1[1]], ''
    if abs(pos1[0] - pos2[0]) == 1 and abs(pos1[1] - pos2[1]) == 1:
        killed = False
        swap(pos1, pos2)
    elif abs(pos1[0] - pos2[0]) == 2 and abs(pos1[1] - pos2[1]) == 2:
        killed = True
        swap(pos1, pos2)
        board[(pos1[0] + pos2[0]) // 2][(pos1[1] + pos2[1]) // 2] = ''
    return board, killed

########################################################################################################################################
########################################################################################################################################

class checkers:
    def __init__(self, epsilon = 0.1, alpha = 0.5):
        self.running = True
        self.screen = pygame.display.set_mode((SIZE, SIZE))
        self.clock = pygame.time.Clock()
        self.reset()
        
    def reset(self):
        self.Q_table = dict()
        self.learning_rate = 0.1
        self.discount_factor = 0.9

        self.board = np.array([black[:-1], black[1:], black[:-1],empty, empty, white[:-1], white[1:], white[:-1]])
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
                        pygame.draw.circle(self.screen, "white",((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
                    elif self.board[row][col] == 'B':
                        pygame.draw.circle(self.screen, "red",((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
        self.can_goto = [[[],[],[],[],[],[],[],[]], [[],[],[],[],[],[],[],[]], [[(3, 1)], [], [(3, 1), (3, 3)], [], [(3, 3), (3, 5)], [], [(3, 5), (3, 7)], []], [[],[],[],[],[],[],[],[]], [[],[],[],[],[],[],[],[]], [[], [], [], [], [], [], [], []] , [[],[],[],[],[],[],[],[]], [[],[],[],[],[],[],[],[]]]

################################################################################################################################

    def paint_green(self, pos):
        pygame.draw.rect(self.screen, "green", (pos[1] * SQUARE_SIZE, pos[0] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

    def update_graphic(self, pos1, pos2):
        self.paint_green(pos1)
        pygame.draw.circle(self.screen, color[self.board[pos2[0]][pos2[1]]], ((pos2[1] * SQUARE_SIZE) + SQUARE_SIZE // 2, (pos2[0] * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
        self.current_player = pos2
        if self.killed:
            self.paint_green( ((pos1[0] + pos2[0]) // 2, (pos1[1] + pos2[1]) // 2) )
    

    def move (self, pos1, pos2):
        print (pos1, pos2)
        if pos1 != None and pos2 in self.can_goto[pos1[0]][pos1[1]]:
            self.current_color = self.board[pos1[0]][pos1[1]]
            self.board, self.killed = move_in_board(self.board, pos1, pos2)
            self.update_graphic(pos1, pos2)
            self.can_goto, self.zigzag, self.killed, game_over = update_possible_moves(self.board, self.killed, self.current_player)
            if game_over:
                self.running = False
                print (f"GAME WON BY : {self.current_color}")


#######################################################################################################################################
    def minimax_play(self):
        evalu, best_move = minimax(self.board, self.killed,(0,0), self.current_player, 3, True)
        self.move(best_move[0], best_move[1])
        while self.zigzag:
            evalu, best_move = minimax(self.board, self.killed, (0,0), self.current_player, 3, True)
            self.move(best_move[0], best_move[1])
######################################################################################################################################

    def assign_score(self):
        for row in range(8):
            for col in range(8):
                if self.can_goto[row][col] == []:
                    self.Q_table[state][row][col[move] = -1
                else:

    def choose_action(self, state):
        if np.random.rand() < epsilon:
            return random.choice(valid_moves(state, self.killed, self.current_player))
        else:
            actions = valid_moves(state, self.killed, self.current_player)
            max_q, max_action = 0, actions[1]
            if state in Q_table:
                for st in Q_table:
                    for move in st:
                        if Q_table[st][move] > max_q:
                            max_q = Q_table[st][move]
                            max_action = move
            return max_action

    def learn(self, current_state, action, reward, next_state):
        if state not in self.Q_table:
            self.Q_table[current_state] = dict()
            for action in valid_moves:
                self.Q_table[current_state][action] = 0
        current_q = 
        next_state = 
        self.Q_table[state][action] += learning_rate * (reward + discount_factor * np.max(Q_table[next_state]) - Q_table[current_state, action])

        trainer.remember(state, action, reward, next_state, done)

    def rl_play():
        current_state = deepcopy(self.board)
        action = choose_action(current_state)
        next_state, killed = move_in_board(current_state, action[0], action[1])
        self.board, self.killed = self.move(action[0], action[1])
        reward = evaluate_board(next_state)
        self.learn(current_state, action, reward, next_state)
        while killed:
            can_goto_list, _, killed, game_over = update_possible_moves(deepcopy(next_state), killed, current_player)
            if can_goto_list[action[1][0]][action[1][1]] != []:
                self.rl_play()
        
##############################################################################################################################
    def execute (self):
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
                        # Human turn
                        self.current_player = selected_piece
                        self.move(selected_piece, (row, col))
                        # Bot turn
                        if selected_piece != None and not self.zigzag:
                            self.rl_play()
                        selected_piece = None
                print(f"Episode: {episode + 1}, Reward: {episode_reward}")
                pygame.display.flip()
                self.clock.tick(60)

###################################################################################################################################


def train_agent(num_of_ep):
  for episode in range(num_of_ep):
    board = checkers()
    obj.execute()

for line in obj.board:
    print (line)

