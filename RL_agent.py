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
        valid_moves = game.update_cangoto() # insert the function which return all possible moves along with reward values (yet to be modified)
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

    def apply_move(self, game, move):
        #to be written
