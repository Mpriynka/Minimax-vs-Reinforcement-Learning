import random
class Agent:
    def __init__(self, game, epsilon = 0.1, alpha = 0.5, player = 'W'):
        self.Q = dict()
        self.new_game = game
        self.epsilon = 0.1
        self.alpha = 0.5
        self.player = 'W'

    def learn_game(self, episodes = 1000):
        for episode in range(episodes):
            self.learn_from_episode()  
# we can even create generations and analyze but yet to study that in detail
    def learn_from_episode(self):
        game = self.new_game()
        best_move, selected_move = self.select_move(game)
        while selected_move:
            selected_move = self.apply_move(game, selected_move)

    def select_move(self, game):
        valid_moves = self.list_of_state_values(self.form_states(game,game.update_cangoto())) 
        if self.player == game.current_player:
            best_move = self.choose_state(valid_moves, True)
        else:
            best_move = self.choose_state(valid_moves, False)

        selected_move = best_move
        if random.random() < self.epsilon:
            selected_move = random.choice(list(valid_moves.keys()))


        return best_move, selected_move

    def choose_state(self, state_and_values :dict, maximizing_player :bool):
        values = state_and_values.values()
        val = max(values) if maximizing_player else min(values)
        return random.choice([state for state, v in state_and_values.items() if v == val])

    def apply_move_and_learn(self, game, move):
       game.move(pos1, pos2) # update it according to checkers class function
       r = self.grant_reward(game)
       #td_target = r
       next_state_value = 0
       next_move = None
       if not game.game_end():#also add game not drawn :
          best_next_move, next_move = self.select_move(game)
          next_state_value = self.state_value(best_next_move)
       curr_state_value = self.state_value(move)
       td_target = r + next_state_value
       self.Q[move] = curr_state_value + self.alpha * (td_target - curr_state_value)
       return next_move

    def grant_reward(self, game) -> int:
		 #update game_end() function to return player in checkers
       if game.game_end() == self.player:
            return 1
       elif game.game_end():
            return -1
       else:
            return 0

    def form_states(self, game, positions :tuple):
       possible_states = []
       for pos in positions:
          new_board = game.board[:]
          new_board[pos[0][0]][pos[0][1]] == ""
          new_board[pos[1][0]][pos[1][1]] == game.current_player
          if abs(pos[0][0] - pos[1][0]) == 2 and abs(pos[0][1] - pos[1][1]) == 2:
             capture_row = (pos[0][0] + pos[1][0]) // 2
             capture_col = (pos[1][0] + pos[1][1]) // 2
             new_board[capture_row][capture_col] == ""
          possible_states.append(new_board)
       return possible_states

    def state_value(self, game_state):
       return self.Q.get(game_state, 0)

    def list_of_state_values(self, possible_states):
       return dict((state, self.state_value(state)) for state in possible_states)

    #execute function and integrate it with pygame
    #save Q values
