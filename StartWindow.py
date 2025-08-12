import pygame
import pygame_gui
from Game import Game

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BUTTON_COLOR = (100, 200, 100)

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Initialize pygame and pygame_gui
pygame.init()
pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Player Game - Start Screen")
Font = pygame.font.SysFont("Arial", 28)

# Create GUI manager
manager = pygame_gui.UIManager((SCREEN_WIDTH, SCREEN_HEIGHT))

# Player data
player_data = []
keyPress = []
pygame.mixer.init()  # Ensure pygame.mixer is initialized

background_image = pygame.image.load('images/background.png')

background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

# Create some UI elements
def create_player_input_fields(player_index):
    y_offset = 110 + (player_index * 140)

    name_label = pygame_gui.elements.UILabel(
        relative_rect=pygame.Rect((60, y_offset), (170, 30)),
        text=f"Player {player_index + 1} Name:",
        manager=manager
    )

    name_input = pygame_gui.elements.UITextEntryLine(
        relative_rect=pygame.Rect((150, y_offset), (150, 40)),
        manager=manager
    )

    # Compute the size of the "Right Key" text dynamically
    right_text_surface = Font.render("Right Key", True, BLACK)
    right_label_width, right_label_height = right_text_surface.get_size()

    labelRightP1 = pygame_gui.elements.UILabel(
        relative_rect=pygame.Rect((500, y_offset), (right_label_width + 20, right_label_height)),
        text="Right Key",
        manager=manager
    )

    # Compute the size of the "Left Key" text dynamically
    left_text_surface = Font.render("Left Key", True, BLACK)
    left_label_width, left_label_height = left_text_surface.get_size()

    labelLeftP1 = pygame_gui.elements.UILabel(
        relative_rect=pygame.Rect((300, y_offset), (left_label_width + 20, left_label_height)),
        text="Left Key",
        manager=manager,
    )

    return name_input, labelRightP1, labelLeftP1


# Create "Start Game" button
def create_start_game_button():
    start_game_button = pygame_gui.elements.UIButton(
        relative_rect=pygame.Rect((300, 500), (200, 50)),
        text="Start Game",
        manager=manager
    )
    return start_game_button


def is_all_fields_filled(name_input, labelLeftP1, labelRightP1):
    if name_input.get_text() != "" and labelLeftP1.text != "Left Key" and labelRightP1.text != "Right Key":
        return True
    return False


def display_message(screen, message, color=(255, 0, 0)):
    # Render the message text
    message_surface = Font.render(message, True, color)
    message_rect = message_surface.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))

    # Draw the background rectangle for the message
    pygame.draw.rect(screen, WHITE, message_rect.inflate(20, 20))  # Add padding around the text
    # Draw the message text
    screen.blit(message_surface, message_rect)
    pygame.display.update()


def is_key_taken(key_name):
    for player in player_data:
        if player["left_key"] == key_name or player["right_key"] == key_name:
            return True
    return False


# Main loop
def main():
    running = True
    clock = pygame.time.Clock()
    player_index = 0

    # Initial UI setup
    name_input, labelRightP1, labelLeftP1 = create_player_input_fields(player_index)
    start_game_button = create_start_game_button()

    while running:
        time_delta = clock.tick(60) / 1000.0  # Update clock for FPS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            manager.process_events(event)

            # Check for UI button press
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == start_game_button:
                    # Check if all fields are filled
                    if not is_all_fields_filled(name_input, labelLeftP1, labelRightP1):
                        print("Error: Please fill all the fields (Name, Left Key, Right Key).")
                        display_message(pygame.display.get_surface(), "Error: Please fill all the fields (Name, Left Key, Right Key).", (255, 0, 0))
                        pygame.time.delay(2000)  # Wait for 2 seconds to show the message
                        continue  # Don't proceed if fields aren't filled

                    # Save player information
                    player_name = name_input.get_text()
                    left_key = labelLeftP1.text
                    right_key = labelRightP1.text

                    # Add the player data to the list with a unique ID starting from 1
                    player_data.append({
                        "ID": len(player_data) + 1,  # ID starts from 1
                        "name": player_name,
                        "left_key": left_key,
                        "right_key": right_key
                    })
                    print(f"Player {player_name} added: Left key = {left_key}, Right key = {right_key}")
                    pickUpSound = pygame.mixer.Sound('sounds/PikatsuEffect.wav')
                    pickUpSound.play()
                    pygame.time.delay(1000)
                    game = Game(player_data[0])  # Create a new Game object, passing player_data

                    game.run()  # Run the game
                    running = False  # Stop the menu loop

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_x, mouse_y = event.pos
                    if labelLeftP1.rect.collidepoint(mouse_x, mouse_y):
                        labelLeftP1.text = "Press left Key"
                        labelLeftP1.rebuild()

                    if labelRightP1.rect.collidepoint(mouse_x, mouse_y):
                        labelRightP1.text = "Press right Key"
                        labelRightP1.rebuild()


            if event.type == pygame.KEYDOWN:
                if labelLeftP1.text == "Press left Key":
                    if pygame.key.name(event.key) != labelRightP1.text:  # Ensure left key is not the same as right key
                        labelLeftP1.text = pygame.key.name(event.key)
                        labelLeftP1.rebuild()
                        pickUpSound = pygame.mixer.Sound('sounds/PiEffect.wav')
                        pickUpSound.play()

                if labelRightP1.text == "Press right Key":
                    if pygame.key.name(event.key) != labelLeftP1.text:  # Ensure right key is not the same as left key
                        labelRightP1.text = pygame.key.name(event.key)
                        labelRightP1.rebuild()
                        pickUpSound = pygame.mixer.Sound('sounds/PiEffect.wav')
                        pickUpSound.play()

        # Update GUI
        manager.update(time_delta)

        # Fill screen with background image
        screen = pygame.display.get_surface()
        screen.blit(background_image, (0, 0))

        # Render the screen
        manager.draw_ui(screen)

        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()