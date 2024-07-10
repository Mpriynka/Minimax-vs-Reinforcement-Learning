import pygame
import numpy as np
import random

# Constants
SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW
SPACE = 20
BLACK = ['B', '', 'B', '', 'B', '', 'B', '', 'B']
EMPTY = ['', '', '', '', '', '', '', '']
WHITE = ['', 'W', '', 'W', '', 'W', '', 'W', '']
OPPONENT = {'W': ['B', 'P'], 'B': ['W', 'Y'], 'Y': ['B', 'P'], 'P': ['W', 'Y']}
COLOR = {'W': "white", 'B': "red", 'Y': "yellow", 'P': "purple"}

# Initialize Pygame
pygame.init()

class Checkers:
    def __init__(self):
        self.running = True
        self.screen = pygame.display.set_mode((SIZE, SIZE))
        self.clock = pygame.time.Clock()
        self.mandatory = set()
        self.board = np.array([BLACK[:-1], BLACK[1:], BLACK[:-1], EMPTY, EMPTY, WHITE[:-1], WHITE[1:], WHITE[:-1]])
        self.current_player = (-1, -1)
        self.current_color = 'W'
        self.killed = False
        self.can_goto = self.update_cangoto()

    def paint_green(self, pos):
        pygame.draw.rect(self.screen, "green", (pos[1] * SQUARE_SIZE, pos[0] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

    def update_cangoto(self):
        def can_go_to(row, col):
            can_goto = []
            piece_color = self.board[row][col]
            if piece_color != 'W':
                if col < 7 and row < 7 and self.board[row + 1][col + 1] == '':
                    can_goto.append((row + 1, col + 1))
                elif col < 6 and row < 6 and (self.board[row + 1][col + 1] in OPPONENT[self.board[row][col]]) and self.board[row + 2][col + 2] == '':
                    can_goto.append((row + 2, col + 2))
                    self.mandatory.add((row, col))
                if col > 0 and row < 7 and self.board[row + 1][col - 1] == '':
                    can_goto.append((row + 1, col - 1))
                elif col > 1 and row < 6 and (self.board[row + 1][col - 1] in OPPONENT[self.board[row][col]]) and self.board[row + 2][col - 2] == '':
                    can_goto.append((row + 2, col - 2))
                    self.mandatory.add((row, col))
            if piece_color != 'B':
                if col < 7 and row > 0 and self.board[row - 1][col + 1] == '':
                    can_goto.append((row - 1, col + 1))
                elif col < 6 and row > 1 and (self.board[row - 1][col + 1] in OPPONENT[self.board[row][col]]) and self.board[row - 2][col + 2] == '':
                    can_goto.append((row - 2, col + 2))
                    self.mandatory.add((row, col))
                if col > 0 and row > 0 and self.board[row - 1][col - 1] == '':
                    can_goto.append((row - 1, col - 1))
                elif col > 1 and row > 1 and (self.board[row - 1][col - 1] in OPPONENT[self.board[row][col]]) and self.board[row - 2][col - 2] == '':
                    can_goto.append((row - 2, col - 2))
                    self.mandatory.add((row, col))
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
                    if self.board[row][col] in OPPONENT[self.current_color]:
                        can_goto_list[row][col] = can_go_to(row, col)
        return can_goto_list

    def move(self, pos1, pos2):
        if len(self.mandatory) != 0 and (pos1 not in self.mandatory or (abs(pos1[0] - pos2[0]) != 2 and abs(pos1[1] - pos2[1]) != 2)):
            return
        if pos1 is not None and pos2 in self.can_goto[pos1[0]][pos1[1]]:
            self.current_color = self.board[pos1[0]][pos1[1]]
            def swap(pos1, pos2):
                if pos2[0] in (0, 7) and self.board[pos1[0]][pos1[1]] == 'W':
                    self.board[pos1[0], pos1[1]] = 'Y'
                elif pos2[0] in (0, 7) and self.board[pos1[0]][pos1[1]] == 'B':
                    self.board[pos1[0], pos1[1]] = 'P'
                else:
                    self.board[pos1[0], pos1[1]] = ''
                self.board[pos2[0], pos2[1]] = self.current_color
            if abs(pos1[0] - pos2[0]) == 2 and abs(pos1[1] - pos2[1]) == 2:
                swap((pos1[0], pos1[1]), (pos2[0], pos2[1]))
                self.board[(pos1[0] + pos2[0]) // 2][(pos1[1] + pos2[1]) // 2] = ''
                self.killed = True
                self.current_player = pos2
                self.can_goto = self.update_cangoto()
            else:
                swap((pos1[0], pos1[1]), (pos2[0], pos2[1]))
                self.killed = False
                self.current_player = pos2
                self.can_goto = self.update_cangoto()

    def is_game_over(self):
        legal_actions = self.get_legal_actions(self.board)
        return len(legal_actions) == 0

    def get_legal_actions(self, state):
        legal_actions = []
        for row in range(ROW):
            for col in range(COL):
                if state[row][col] == self.current_color:
                    legal_actions.extend([(row, col), action] for action in self.can_goto[row][col])
        return legal_actions


class QLearningAgent:
    def __init__(self, alpha, gamma, epsilon):
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.q_values = {}

    def get_q_value(self, state, action):
        if (state.tobytes(), action) not in self.q_values:
            self.q_values[(state.tobytes(), action)] = 0.0
        return self.q_values[(state.tobytes(), action)]

    def update_q_value(self, state, action, new_q_value):
        self.q_values[(state.tobytes(), action)] = new_q_value

    def get_best_action(self, state, actions):
        best_action = None
        best_q_value = float('-inf')
        for action in actions:
            q_value = self.get_q_value(state, action)
            if q_value > best_q_value:
                best_action = action
                best_q_value = q_value
        return best_action

    def get_epsilon_greedy_action(self, state, legal_actions):
        if random.random() < self.epsilon:
            return random.choice(legal_actions)
        else:
            return self.get_best_action(state, legal_actions)

    def update_q_values(self, state, action, reward, next_state):
        next_legal_actions = game.get_legal_actions(next_state)
        best_next_action = self.get_best_action(next_state, next_legal_actions)
        target = reward + self.gamma * self.get_q_value(next_state, best_next_action)
        new_q_value = (1 - self.alpha) * self.get_q_value(state, action) + self.alpha * target
        self.update_q_value(state, action, new_q_value)

    def q_learning(self, num_episodes):
        for episode in range(num_episodes):
            game = Checkers()
            while game.running:
                state = game.board
                legal_actions = game.get_legal_actions(state)
                if not legal_actions:
                    break
                action = self.get_epsilon_greedy_action(state, legal_actions)
                next_state = game.perform_action(action)
                reward = self.get_reward(next_state)
                self.update_q_values(state, action, reward, next_state)
                if game.is_game_over():
                    break
                self.epsilon *= 0.99

    def perform_action(self, action):
        pos1, pos2 = action
        game.move(pos1, pos2)
        return game.board

    def get_reward(self, state):
        if game.is_game_over():
            if game.current_color == 'W':
                return 1.0
            else:
                return -1.0
        else:
            return 0.0

# Initialize the Q-learning agent
alpha = 0.1
gamma = 0.9
epsilon = 0.2
agent = QLearningAgent(alpha, gamma, epsilon)

# Train the agent
num_episodes = 1000
agent.q_learning(num_episodes)
