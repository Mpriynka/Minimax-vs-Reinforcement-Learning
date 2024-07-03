import pygame
import numpy
SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW
SPACE = 20
pygame.init()
class pos:
	def __init__(self):
		self.running = True
		self.screen = pygame.display.set_mode((SIZE, SIZE))
		self.clock = pygame.time.Clock()
		self.pos = [[0 for _ in range(COL)] for _ in range(ROW)]
		self.assign_positions()

	def assign_positions(self):
		for row in range(ROW):
			for col in range(COL):
				if (row + col) % 2:
					if row < 3:
						self.pos[row][col] = -1
					elif row > 4:
						self.pos[row][col] = 1

	def create(self):
		for row in range(ROW):
			for col in range(COL):
				color = "white" if (row + col) % 2 == 0 else "black"
				pygame.draw.rect(self.screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
				if self.pos[row][col] == -1:
					pygame.draw.circle(self.screen, "green",((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
				elif self.pos[row][col] == 1:
					pygame.draw.circle(self.screen, "blue",((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
					
	def update_cangoto(self):
		mandatory = set()
		can_goto = []
		for row in range(0, 8):
			can_goto.append([])
			for col in range(0, 8):
				can_goto[row].append([])
				if self.pos[row][col] != 0:
					color = self.pos[row][col]
					opp = {1: [-1], -1: [1]}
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
				self.pos[end_row][end_col] = self.pos[start_row][start_col]
				self.pos[start_row][start_col] = 0

		# if (self.pos[end_row][end_col] == 'blue' and end_row == 0) :
		# 	self.pos[end_row][end_col] = 3
		# 	pygame.draw.circle(self.screen, "yellow",((end_col * SQUARE_SIZE) + SQUARE_SIZE // 2, (end_row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
		# 	# self.pos[end_row][end_col] == 'yellow'
		# elif (self.pos[end_row][end_col] == 'green' and end_row == 7):
		# 	self.pos[end_row][end_col] = 2
		# 	pygame.draw.circle(self.screen, "orange",((end_col * SQUARE_SIZE) + SQUARE_SIZE // 2, (end_row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
		# 	# self.pos[end_row][end_col] == 'orange'
		return True

	def execute(self):
		selected_piece = None
		while self.running:
			for event in pygame.event.get():
				if event.type == pygame.QUIT:
				   self.running = False
				elif event.type == pygame.MOUSEBUTTONDOWN:
					x, y = pygame.mouse.get_pos()
					row, col = y // SQUARE_SIZE , x // SQUARE_SIZE
					if selected_piece is None:
						if self.pos[row][col] != 0:
							selected_piece = (row, col)
					else:
						self.move_piece(selected_piece, (row, col))
						selected_piece = None
			self.create()
			pygame.display.flip()
			self.clock.tick(60)
		pygame.quit()

game = pos()
game.execute()


