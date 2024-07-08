def evaluate_board(self) -> int:
	score = 0
	good_pos = 50
	capture = 70
	piece_score = 100
	king_score = 200

	def can_capture(row :int, col :int) -> bool:
		possible = {[row - 1, col - 1], [row + 1, col + 1], [row - 1, col + 1], [row + 1, col -1]}
		opp = {'W' : ['B', 'P'], 'Y' : ['B', 'P'], 'B' :['W', 'Y'], 'P' :['W', 'Y']}
		for move in possible:
			r, c = move
<<<<<<< HEAD
			if (board[r][c] in opp[board[r + 1][c + 1]])  and self.board[r - 1][c - 1] == '':
				return True
			elif (board[r][c] in opp[board[r - 1][c - 1]]) and self.board[r + 1][c + 1] == 0:
				return True
			elif (board[r][c] in opp[board[r + 1][c - 1]]) and self.board[r - 1][c + 1] == 0:
				return True
			elif (board[r][c] in opp[board[r - 1][c + 1]]) and self.board[r + 1][c - 1] == 0:
=======
			if (board[r][c] in opp[board[r + 1][c + 1]])  and board[r - 1][c - 1] == '':
				return True
			elif (board[r][c] in opp[board[r - 1][c - 1]]) and self.pos[r + 1][c + 1] == 0:
				return True
			elif (board[r][c] in opp[board[r + 1][c - 1]]) and self.pos[r - 1][c + 1] == 0:
				return True
			elif (board[r][c] in opp[board[r - 1][c + 1]]) and self.pos[r + 1][c - 1] == 0:
>>>>>>> 2eeb9316f8d2eb4fbd0fbc709155dcae0be8b257
				return True
		return False

	for row in range(8):
		for col in range(8):
<<<<<<< HEAD
			piece = self.board[row][col]
=======
			piece = board[row][col]
>>>>>>> 2eeb9316f8d2eb4fbd0fbc709155dcae0be8b257
			if piece == 'W':
				score += piece_score

				if can_capture(row, col):
					score += capture
			elif piece == 'Y':
				score += king_score

				if can_capture(row, col):
					score += capture
			elif piece == 'B':
				score -= piece_score

				if can_capture(row, col):
					score -= capture
			elif piece == 'P':
				score -= king_score

				if can_capture(row, col):
					score -= capture
			

			if (row >= 2 and row <= 5) and (col >= 2 and col <= 5):
				if (piece == 'W' or piece == 'Y'):
					score += good_pos
				elif piece == 'B' or piece == 'P':
					score -= good_pos
		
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



