import pygame
import sys

pygame.init()

SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW
SPACE = 20
LIGHT_BROWN = (205, 133, 63)
DARK_BROWN = (139, 69, 19)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Create the screen
screen = pygame.display.set_mode((SIZE, SIZE))
pygame.display.set_caption('Checkers Game')

# Fonts
title_font = pygame.font.Font(None, 72)
button_font = pygame.font.Font(None, 36)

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

    # Draw animated checkers piece
    row = 3  # Row for the moving piece
    start_col = 1
    end_col = 6
    piece_x = start_col * SQUARE_SIZE + (animation_step % ((end_col - start_col + 1) * SQUARE_SIZE))
    piece_y = row * SQUARE_SIZE + SQUARE_SIZE // 2
    pygame.draw.circle(screen, RED, (piece_x, piece_y), SQUARE_SIZE // 3)

    title_text = title_font.render('Welcome to Checkers Game', True, BLACK)
    screen.blit(title_text, (SIZE // 2 - title_text.get_width() // 2, SIZE // 4))

    rules_button = pygame.Rect(SIZE // 4, SIZE // 2, SIZE // 2, 50)
    play_button = pygame.Rect(SIZE // 4, SIZE // 2 + 100, SIZE // 2, 50)

    pygame.draw.rect(screen, BLACK, rules_button)
    pygame.draw.rect(screen, BLACK, play_button)

    rules_text = button_font.render('Click to see rules', True, LIGHT_BROWN)
    play_text = button_font.render('Play now', True, LIGHT_BROWN)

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

# Function to start the game (placeholder)
def start_game():
    screen.fill(BLACK)
    player_button, minimax_button, rl_button = game_mode_selection()
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if player_button.collidepoint(event.pos):
                    print("Starting 2 Player Game...")
                    return 
                elif minimax_button.collidepoint(event.pos):
                    print("Starting vs Minimax Bot...")
                    return 
                elif rl_button.collidepoint(event.pos):
                    print("Starting vs RL Bot...")
                    return 

# Main loop
def main():
    running = True
    in_home_page = True
    in_rules_page = False
    animation_step = 0

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if in_home_page:
                    rules_button, play_button = home_page(animation_step)
                    if rules_button.collidepoint(event.pos):
                        in_home_page = False
                        in_rules_page = True
                    elif play_button.collidepoint(event.pos):
                        in_home_page = False
                        start_game()
                elif in_rules_page:
                    back_button = rules_page()
                    if back_button.collidepoint(event.pos):
                        in_home_page = True
                        in_rules_page = False

        if in_home_page:
            home_page(animation_step)
            animation_step += 1  

        elif in_rules_page:
            rules_page()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
