def evalute_board(self) -> int:
	score = 0
	good_pos = 50
	piece_score = 100
	king_score = 200
	for row in range(8):
		for col in range(8):
			if board[row][col] == 'W':
				score += piece_score
			elif board[row][col] == 'Y':
				score += king_score
			elif board[row][col] == 'B':
				score -= piece_score
			elif board[row][col] == 'P':
				score -= king_score
	return score		


def minimax(self, board, depth :int, alpha :int, beta :int, maximizing_player :bool):
	if depth == 0 or self.game_end():
		return self.evaluate_board()
	
	if maximizing_player:
		max_eval = float('-inf')
		moves = self.possible_moves()
		for position in moves:
			new_board = self.mouse_move()
			eval = minimax(new_board, depth - 1, alpha, beta, False)
			max_eval = max(max_eval ,eval)
			alpha = max(alpha, eval)
			if beta <= alpha:
				break
		return max_eval
	else:
		min_eval = float('inf')
		moves = self.possible_moves()
		for position in moves:
			new_board = self.mouse_move(board)
			eval = minimax(new_board, depth - 1, alpha, beta, True)
			min_eval = min(min_eval, eval)
			beta = min(beta, eval)
			if beta <= alpha:
				break
		return min_eval



