import pygame
import pygame_gui

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BUTTON_COLOR = (100, 200, 100)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
pygame.init()

pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Finish Game Window")
Font = pygame.font.SysFont("Arial", 28)

# Create GUI manager
manager = pygame_gui.UIManager((SCREEN_WIDTH, SCREEN_HEIGHT))

# Create "Restart Game" and "Start New Game" buttons
def create_finish_game_buttons():
    restart_button = pygame_gui.elements.UIButton(
        relative_rect=pygame.Rect((150, 450), (200, 50)),
        text="Restart Game",
        manager=manager
    )

    start_new_game_button = pygame_gui.elements.UIButton(
        relative_rect=pygame.Rect((450, 450), (200, 50)),
        text="Start New Game",
        manager=manager
    )

    return restart_button, start_new_game_button


# Main function to handle the finish game window
def FinishGameWindow(player_data, is_victory):
    from Game import Game
    from StartWindow import main
    running = True
    clock = pygame.time.Clock()

    # Set up buttons and game result message
    restart_button, start_new_game_button = create_finish_game_buttons()

    # Determine if the player won or lost
    result_message = f"{player_data['name']} You Win!" if is_victory else "Game Over!"
    result_color = GREEN if is_victory else RED

    # Display game result message
    screen = pygame.display.get_surface()

    while running:
        time_delta = clock.tick(60) / 1000.0  # Update clock for FPS

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            manager.process_events(event)

            # Check for button presses
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == restart_button:
                    game = Game(player_data)  # Create a new Game object, passing player_data
                    game.run()  # Run the game
                    running = False  # Stop the menu loop

                if event.ui_element == start_new_game_button:
                    main()  # Run the main function that starts the StartWindow
                    running = False

        # Update GUI
        manager.update(time_delta)

        # Fill screen with white background
        screen.fill(WHITE)

        # Render the result message in the center of the screen
        result_label = Font.render(result_message, True, result_color)
        label_rect = result_label.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        screen.blit(result_label, label_rect)

        # Render the UI
        manager.draw_ui(screen)

        pygame.display.update()

    pygame.quit()
