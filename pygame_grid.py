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

	def create(self):
		for row in range(ROW):
			for col in range(COL):
				color = "red" if (row + col) % 2 == 0 else "black"
				pygame.draw.rect(self.screen, color, (row * SQUARE_SIZE, col * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
				if color == "black":
					if col < 3:
						pygame.draw.circle(self.screen, "green",((row * SQUARE_SIZE) + SQUARE_SIZE // 2, (col * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)
					elif col > 4:
						pygame.draw.circle(self.screen, "blue",((row * SQUARE_SIZE) + SQUARE_SIZE // 2, (col * SQUARE_SIZE + SQUARE_SIZE // 2)), SQUARE_SIZE // 2 - SPACE)

	def execute(self):
		while self.running:
			for event in pygame.event.get():
				if event.type == pygame.QUIT:
				   self.running = False
			self.create()
			pygame.display.flip()
			self.clock.tick(60)
		pygame.quit()

game = board()
game.execute()
