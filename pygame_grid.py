import pygame
SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW
SPACE = 20
pygame.init()

class board:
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
				color = "red" if (row + col) % 2 == 0 else "black"
				pygame.draw.rect(self.screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
				if self.pos[row][col] == -1:
					pygame.draw.circle(self.screen, "green",((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
				elif self.pos[row][col] == 1:
					pygame.draw.circle(self.screen, "blue",((col * SQUARE_SIZE) + SQUARE_SIZE // 2, (row * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)

	def move_piece(self, start :tuple[int, int], end :tuple[int, int]):
		start_row, start_col = start
		end_row, end_col = end
		if start_row != end_row and start_col != end_col:

			if self.pos[end_row][end_col] == 0:

				if abs(end_row - start_row) == 2 and abs(end_row - start_row) == 2:
					capture_row = (start_row + end_row) // 2
					capture_col = (start_col + end_col) // 2
					
					if self.pos[capture_row][capture_col] != 0 and (capture_row * 2 == (start_row + end_row)) and (capture_col * 2 == (start_col + end_col)) :
						self.pos[capture_row][capture_col] = 0
						self.pos[end_row][end_col] = self.pos[start_row][start_col]
						self.pos[start_row][start_col] = 0

				if abs(start_col - end_col) == 1 and abs(start_row - end_row) == 1:
					self.pos[end_row][end_col] = self.pos[start_row][start_col]
					self.pos[start_row][start_col] = 0
				 	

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

game = board()
game.execute()
