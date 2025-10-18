import pygame
import sys
import random
import dealer_logic
import os
from ui import Button  # Import Button from ui.py

# Initialize pygame and mixer
pygame.init()
pygame.mixer.init()

# Create resizable window
infoObject = pygame.display.Info()
SCREEN_WIDTH = int(infoObject.current_w * 0.9)
SCREEN_HEIGHT = int(infoObject.current_h * 0.9)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Art Dealer Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_BLUE = (173, 216, 230)
DARK_BLUE = (0, 0, 139)
GREEN = (0, 200, 0)
RED = (255, 0, 0)

# Fonts
font_large = pygame.font.SysFont(None, 50)
font_small = pygame.font.SysFont(None, 28)

# Helper to get resource path (PyInstaller-safe)
def resource_path(relative_path):
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath("")
    return os.path.join(base_path, relative_path)

# Load card images
def load_card_images():
    cards_folder = resource_path(os.path.join("assets", "cards"))
    card_images = {}
    suits = ["clubs", "diamonds", "hearts", "spades"]
    ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

    for suit in suits:
        for rank in ranks:
            card_name = f"{suit}_{rank}"
            image_path = os.path.join(cards_folder, f"{card_name}.png")
            if os.path.exists(image_path):
                card_image = pygame.image.load(image_path)
                scale_width = SCREEN_WIDTH // 12
                scale_height = int(scale_width * 1.4)
                card_image = pygame.transform.scale(card_image, (scale_width, scale_height))
                card_images[card_name] = card_image
            else:
                print(f"Missing image: {image_path}")

    return card_images

card_images = load_card_images()

# Load sounds
background_music = resource_path("assets/sounds/background_music.mp3")
click_sound = pygame.mixer.Sound(resource_path("assets/sounds/click.mp3"))
win_sound = pygame.mixer.Sound(resource_path("assets/sounds/win.mp3"))
lose_sound = pygame.mixer.Sound(resource_path("assets/sounds/lose.mp3"))

# Play background music
pygame.mixer.music.load(background_music)
pygame.mixer.music.play(-1)  # Loop forever

# Load balloon images
balloon1 = pygame.image.load(resource_path("assets/animations/balloons/balloon1.png"))
balloon2 = pygame.image.load(resource_path("assets/animations/balloons/balloon2.png"))

# Utility: play click sound
def play_click():
    click_sound.play()

# Start screen
def start_screen():
    buttons = [
        Button("K–2", SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 - 100, 200, 60, lambda: (play_click(), game_screen("K–2"))),
        Button("3–5", SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2, 200, 60, lambda: (play_click(),game_screen("3–5"))),
        Button("6–8", SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 + 100, 200, 60, lambda: (play_click(),game_screen("6–8"))),
        Button("Exit", SCREEN_WIDTH - 150, 20, 120, 40, quit_game, color=RED)
    ]
    running = True
    while running:
        screen.fill(WHITE)
        title_surface = font_large.render("Art Dealer Game", True, DARK_BLUE)
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
        screen.blit(title_surface, title_rect)

        for button in buttons:
            button.draw(screen, font_large)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                for button in buttons:
                    if button.is_clicked(pos):
                        button.callback()
                        running = False

        pygame.display.flip()

# Balloon animation
def animate_balloons():
    positions = [[SCREEN_WIDTH//2 - 50, SCREEN_HEIGHT], [SCREEN_WIDTH//3, SCREEN_HEIGHT + 100]]
    for _ in range(150):  # ~5 seconds of animation
        screen.fill(WHITE)
        for i, balloon in enumerate([balloon1, balloon2]):
            positions[i][1] -= 4  # move up
            screen.blit(balloon, positions[i])
        pygame.display.flip()
        pygame.time.delay(30)

# End screen
def end_screen(message, color, level):
    if "🎉" in message:
        win_sound.play()
        animate_balloons()
    else:
        lose_sound.play()

    buttons = [
        Button("Play Again", SCREEN_WIDTH//2 - 150, SCREEN_HEIGHT//2 + 50, 200, 50, lambda: (play_click(), game_screen(level))),
        Button("Change Level", SCREEN_WIDTH//2 - 150, SCREEN_HEIGHT//2 + 120, 200, 50, lambda: (play_click(), start_screen())),
        Button("Exit", SCREEN_WIDTH//2 - 150, SCREEN_HEIGHT//2 + 190, 200, 50, lambda: (play_click(), quit_game()), color=RED)
    ]

    running = True
    while running:
        screen.fill(WHITE)
        msg_surface = font_large.render(message, True, color)
        msg_rect = msg_surface.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
        screen.blit(msg_surface, msg_rect)

        for button in buttons:
            button.draw(screen, font_small)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                for button in buttons:
                    if button.is_clicked(pos):
                        button.callback()
                        running = False

        pygame.display.flip()

# Game screen
def game_screen(level):
    dealer_pattern = dealer_logic.get_random_pattern(level)
    print(f"Dealer Pattern (debug): {dealer_pattern}")

    deck = list(card_images.keys())
    random.shuffle(deck)
    selected_cards = []
    feedback_message = ""
    feedback_color = BLACK
    guess_count = 0
    max_guesses = 3

    # Get pattern list
    if level == "K–2":
        pattern_list = dealer_logic.patterns_k2
    elif level == "3–5":
        pattern_list = dealer_logic.patterns_35
    else:
        pattern_list = dealer_logic.patterns_68

    selected_pattern_idx = None
    scroll_offset = 0  # For scrolling patterns

    # Buttons
    exit_button = Button("Exit", SCREEN_WIDTH - 150, 20, 120, 40, lambda: (play_click(), quit_game()), color=RED)
    submit_button = Button("Submit", SCREEN_WIDTH - 300, SCREEN_HEIGHT - 130, 120, 40, lambda: (play_click(), submit_cards()))
    clear_button = Button("Clear", SCREEN_WIDTH - 160, SCREEN_HEIGHT - 130, 120, 40, lambda: (play_click(), clear_selection()))
    next_button = Button("Next", SCREEN_WIDTH - 300, SCREEN_HEIGHT - 70, 120, 40, lambda: (play_click(), next_cards()))
    hint_button = Button("Hint", SCREEN_WIDTH - 160, SCREEN_HEIGHT - 70, 120, 40, lambda: (play_click(), show_hint()))


    def clear_selection():
        selected_cards.clear()

    def next_cards():
        nonlocal deck, feedback_message, feedback_color, guess_count
        from itertools import combinations
        found = False
        attempts = 0
        max_attempts = 100
        while not found and attempts < max_attempts:
            random.shuffle(deck)
            for combo in combinations(deck[:12], 4):
                result, _ = dealer_logic.check_cards_against_pattern(combo, dealer_pattern)
                if result:
                    found = True
                    break
            attempts += 1
        clear_selection()
        feedback_message = ""
        feedback_color = BLACK
        guess_count = 0
        if not found:
            feedback_message = "⚠️ No valid answer found after shuffling. Try again or restart."
            feedback_color = RED

    def show_hint():
        nonlocal feedback_message, feedback_color
        feedback_message = "💡 Think about color, suit, or number patterns!"
        feedback_color = DARK_BLUE

    def submit_cards():
        nonlocal feedback_message, feedback_color, guess_count

        if len(selected_cards) < 4:
            feedback_message = "Select 4 cards first!"
            feedback_color = RED
            return

        # Check if cards match dealer's secret pattern
        result, reason = dealer_logic.check_cards_against_pattern(
            selected_cards, dealer_pattern
        )
        if not result:
            feedback_message = f"❌ {reason}"
            feedback_color = RED
            return

        # Now check if guessed pattern matches dealer's pattern
        if selected_pattern_idx is None:
            feedback_message = "Select a pattern to guess!"
            feedback_color = RED
            return

        guessed_pattern = pattern_list[selected_pattern_idx]
        print(f"Guessed Pattern (debug): {guessed_pattern}")
        if guessed_pattern == dealer_pattern:
            end_screen("🎉 You found the pattern!", GREEN, level)
        else:
            guess_count += 1
            if guess_count >= max_guesses:
                end_screen(f"❌ Out of guesses! The pattern was: {dealer_pattern}", RED, level)
            else:
                feedback_message = f"❌ Wrong guess! {max_guesses - guess_count} guesses left."
                feedback_color = RED

    running = True
    while running:
        screen.fill(WHITE)

        # Title
        title_surface = font_large.render(f"{level} Level", True, DARK_BLUE)
        screen.blit(title_surface, (40, 20))

        # Draw Cards (3 rows of 4 cards)
        for i, card in enumerate(deck[:12]):
            x = 50 + (i % 4) * 150
            y = 100 + (i // 4) * 180
            card_img = pygame.transform.smoothscale(card_images[card], (100, 140))
            screen.blit(card_img, (x, y))
            rect = pygame.Rect(x, y, 100, 140)
            if card in selected_cards:
                pygame.draw.rect(screen, GREEN, rect, 4)

        # Pattern Box (Top Right)
        pattern_box_width = SCREEN_WIDTH // 3
        pattern_box_height = SCREEN_HEIGHT // 2
        pattern_box_x = SCREEN_WIDTH - pattern_box_width - 40
        pattern_box_y = 80
        pygame.draw.rect(screen, LIGHT_BLUE, (pattern_box_x, pattern_box_y, pattern_box_width, pattern_box_height), border_radius=10)
        pattern_title = font_small.render("Guess the pattern (click):", True, BLACK)
        screen.blit(pattern_title, (pattern_box_x + 10, pattern_box_y + 10))

        # Scrollable pattern list
        patterns_to_show = 10
        for idx in range(scroll_offset, min(len(pattern_list), scroll_offset + patterns_to_show)):
            y_offset = pattern_box_y + 40 + (idx - scroll_offset) * 25
            color = GREEN if selected_pattern_idx == idx else BLACK
            pat_surface = font_small.render(pattern_list[idx], True, color)
            screen.blit(pat_surface, (pattern_box_x + 20, y_offset))

        # Feedback
        if feedback_message:
            fb_surface = font_small.render(feedback_message, True, feedback_color)
            screen.blit(fb_surface, (50, SCREEN_HEIGHT - 150))

        # Buttons
        exit_button.draw(screen, font_small)
        submit_button.draw(screen, font_small)
        clear_button.draw(screen, font_small)
        next_button.draw(screen, font_small)
        hint_button.draw(screen, font_small)

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                # Select/deselect cards
                for i, card in enumerate(deck[:12]):
                    x = 50 + (i % 4) * 150
                    y = 100 + (i // 4) * 180
                    rect = pygame.Rect(x, y, 100, 140)
                    if rect.collidepoint(pos):
                        if card in selected_cards:
                            selected_cards.remove(card)
                        elif len(selected_cards) < 4:
                            selected_cards.append(card)
                # Select pattern
                for idx in range(scroll_offset, min(len(pattern_list), scroll_offset + patterns_to_show)):
                    pat_rect = pygame.Rect(pattern_box_x + 20, pattern_box_y + 40 + (idx - scroll_offset) * 25, pattern_box_width - 40, 20)
                    if pat_rect.collidepoint(pos):
                        selected_pattern_idx = idx
                # Buttons
                if exit_button.is_clicked(pos):
                    exit_button.callback()
                elif submit_button.is_clicked(pos):
                    submit_button.callback()
                elif clear_button.is_clicked(pos):
                    clear_button.callback()
                elif next_button.is_clicked(pos):
                    next_button.callback()
                elif hint_button.is_clicked(pos):
                    hint_button.callback()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    if scroll_offset + patterns_to_show < len(pattern_list):
                        scroll_offset += 1
                elif event.key == pygame.K_UP:
                    if scroll_offset > 0:
                        scroll_offset -= 1

            elif event.type == pygame.MOUSEWHEEL:
                # Mouse wheel scrolling
                if event.y < 0:  # Scroll down
                    if scroll_offset + patterns_to_show < len(pattern_list):
                        scroll_offset += 1
                elif event.y > 0:  # Scroll up
                    if scroll_offset > 0:
                        scroll_offset -= 1

        pygame.display.flip()

def quit_game():
    pygame.quit()
    sys.exit()

# Start
start_screen()
