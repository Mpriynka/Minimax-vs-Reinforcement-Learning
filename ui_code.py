import pygame
import sys
import time

pygame.init()

SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW
DARK_WOOD = (115, 80, 50)  
LIGHT_WOOD = (240, 217, 181) 
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BUTTON_COLOR = (50, 205, 50)
BUTTON_PRESSED_COLOR = (34, 139, 34)

# Create the screen
screen = pygame.display.set_mode((SIZE, SIZE))
pygame.display.set_caption('Checkers Game')

# Fonts
title_font = pygame.font.SysFont(None, 72, bold = True)
button_font = pygame.font.Font(None, 36)

# Load welcome image
sprite_image = pygame.image.load('welcome.png')
sprite_image = pygame.transform.scale(sprite_image, (SQUARE_SIZE, SQUARE_SIZE))

# Load welcome background image
welcome_bg_image = pygame.image.load('bg5.png')
welcome_bg_image = pygame.transform.scale(welcome_bg_image, (SIZE, SIZE))

# Checkers board setup
def draw_board():
    for row in range(ROW):
        for col in range(COL):
            color = LIGHT_WOOD if (row + col) % 2 == 0 else DARK_WOOD
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
    pygame.draw.rect(screen, BLACK, (0, 0, SIZE, SIZE), 3)

# Function to display the welcome screen
def welcome_screen():
    screen.blit(welcome_bg_image, (0, 0))  
    colors = [pygame.Color("red"), pygame.Color("green"), pygame.Color("blue"), pygame.Color("yellow"), pygame.Color("orange")]
    for i, color in enumerate(colors):
        pygame.draw.circle(screen, color, (SIZE // 2 + i * 20, SIZE // 1.2), 10)
   
    # Add sprite animation
    for i in range(8):
        screen.blit(sprite_image, (i * SQUARE_SIZE, SIZE // 1.5))
        pygame.display.flip()
        time.sleep(0.4)
    
    pygame.display.flip()
    time.sleep(1)

# Function to display the home page with animation
def home_page(animation_step):
    screen.fill(BLACK)
    draw_board()

    # Draw animated checkers piece
    start_row = 0
    start_col = 0
    piece_x = (start_col + (animation_step % ROW)) * SQUARE_SIZE + SQUARE_SIZE // 2
    piece_y = (start_row + (animation_step % COL)) * SQUARE_SIZE + SQUARE_SIZE // 2
    pygame.draw.circle(screen, WHITE, (piece_x, piece_y), SQUARE_SIZE // 3)

    title_text = title_font.render('Welcome to Checkers Game', True, BLACK)
    screen.blit(title_text, (SIZE // 2 - title_text.get_width() // 2, SIZE // 6))

    rules_button = pygame.Rect(SIZE // 4, SIZE // 2, SIZE // 2, 50)
    play_button = pygame.Rect(SIZE // 4, SIZE // 2 + 100, SIZE // 2, 50)

    draw_3d_button(rules_button, "Click to see rules", False)
    draw_3d_button(play_button, "Play now", False)

    pygame.display.flip()

    return rules_button, play_button

# Function to draw 3D effect buttons
def draw_3d_button(rect, text, pressed):
    color = BUTTON_COLOR if not pressed else BUTTON_PRESSED_COLOR
    pygame.draw.rect(screen, color, rect)
    pygame.draw.rect(screen, WHITE, rect, 3)
    button_text = button_font.render(text, True, BLACK if not pressed else WHITE)
    screen.blit(button_text, (rect.x + (rect.width - button_text.get_width()) // 2,
                             rect.y + (rect.height - button_text.get_height()) // 2))

# Function to display the game mode selection page
def game_mode_selection():
    screen.fill(BLACK)

    title_text = title_font.render('Select Game Mode', True, LIGHT_WOOD)
    screen.blit(title_text, (SIZE // 2 - title_text.get_width() // 2, SIZE // 4))

    player_button = pygame.Rect(SIZE // 4, SIZE // 2, SIZE // 2, 50)
    minimax_button = pygame.Rect(SIZE // 4, SIZE // 2 + 100, SIZE // 2, 50)
    rl_button = pygame.Rect(SIZE // 4, SIZE // 2 + 200, SIZE // 2, 50)
    back_button = pygame.Rect(SIZE // 4, SIZE // 2 + 300, SIZE // 2, 50)

    draw_3d_button(player_button, "2 Player Game", False)
    draw_3d_button(minimax_button, "vs Minimax Bot", False)
    draw_3d_button(rl_button, "vs RL Bot", False)
    draw_3d_button(back_button, "Back to Home", False)

    pygame.display.flip()

    return player_button, minimax_button, rl_button, back_button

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
        text = button_font.render(line, True, LIGHT_WOOD)
        screen.blit(text, (SIZE // 10, SIZE // 10 + i * 40))

    back_button = pygame.Rect(SIZE // 4, SIZE // 2 + 200, SIZE // 2, 50)
    draw_3d_button(back_button, "Back to Home", False)

    pygame.display.flip()

    return back_button

# Function to start the game (placeholder)
def start_game():
    screen.fill(BLACK)
    player_button, minimax_button, rl_button, back_button = game_mode_selection()
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if player_button.collidepoint(event.pos):
                    draw_3d_button(player_button, "2 Player Game", True)
                    pygame.display.flip()
                    time.sleep(0.1)
                    draw_3d_button(player_button, "2 Player Game", False)
                    print("Starting 2 Player Game...")
                    return 
                elif minimax_button.collidepoint(event.pos):
                    draw_3d_button(minimax_button, "vs Minimax Bot", True)
                    pygame.display.flip()
                    time.sleep(0.1)
                    draw_3d_button(minimax_button, "vs Minimax Bot", False)
                    print("Starting vs Minimax Bot...")
                    return 
                elif rl_button.collidepoint(event.pos):
                    draw_3d_button(rl_button, "vs RL Bot", True)
                    pygame.display.flip()
                    time.sleep(0.1)
                    draw_3d_button(rl_button, "vs RL Bot", False)
                    print("Starting vs RL Bot...")
                    return 
                elif back_button.collidepoint(event.pos):
                    draw_3d_button(back_button, "Back to Home", True)
                    pygame.display.flip()
                    time.sleep(0.1)
                    draw_3d_button(back_button, "Back to Home", False)
                    return

# Main loop
def play():
    running = True
    in_home_page = False
    in_rules_page = False
    in_game_mode = False
    animation_step = 0

    welcome_screen()
    in_home_page = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if in_home_page:
                    rules_button, play_button = home_page(animation_step)
                    if rules_button.collidepoint(event.pos):
                        draw_3d_button(rules_button, "Click to see rules", True)
                        pygame.display.flip()
                        time.sleep(0.1)
                        draw_3d_button(rules_button, "Click to see rules", False)
                        in_home_page = False
                        in_rules_page = True
                    elif play_button.collidepoint(event.pos):
                        draw_3d_button(play_button, "Play now", True)
                        pygame.display.flip()
                        time.sleep(0.1)
                        draw_3d_button(play_button, "Play now", False)
                        in_home_page = False
                        in_game_mode = True
                elif in_rules_page:
                    back_button = rules_page()
                    if back_button.collidepoint(event.pos):
                        draw_3d_button(back_button, "Back to Home", True)
                        pygame.display.flip()
                        time.sleep(0.1)
                        draw_3d_button(back_button, "Back to Home", False)
                        in_home_page = True
                        in_rules_page = False
                elif in_game_mode:
                    start_game()
                    in_game_mode = False
                    in_home_page = True

        if in_home_page:
            home_page(animation_step)
            animation_step += 1 
            time.sleep(1)  # Slow down the animation 

        elif in_rules_page:
            rules_page()

    pygame.quit()
    sys.exit()


play()
