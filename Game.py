import pygame
import pygame_gui
from Player import Player
from Ball import Food
from FinishGameWindow import FinishGameWindow
import random

pygame.init()

FINISH_GAME = 50
FINISH_GAME_SCORE = 10
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600


def draw_lives(screen, player):
    """Function to draw the hearts representing the player's lives."""
    heart_image = pygame.image.load('images/Heart.png')  # Load the heart image
    heart_width = 30  # Heart width
    heart_gap = 5  # Gap between hearts
    x_offset = 650  # Starting position of hearts (right side of the screen)
    y_offset = 10  # Vertical position of hearts

    for i in range(player.live):  # Each life of the player will be represented by a heart
        # The hearts' positions will be adjusted based on the gaps between them
        screen.blit(heart_image, (x_offset + (i * (heart_width + heart_gap)), y_offset))


# Function that manages the game
def Game(player_data):
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  # Screen of size 800x600
    pygame.display.set_caption("Game")

    background_image = pygame.image.load('images/background1.png')

    background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

    sprite_sheet_image = pygame.image.load('images/poken-sheet.png').convert_alpha()

    # Create the player
    player = Player(player_data["name"], 400, 500, sprite_sheet_image)  # Create a player object using the player data

    clock = pygame.time.Clock()

    # Create the GUI manager (pygame_gui)
    manager = pygame_gui.UIManager((SCREEN_WIDTH, 600))

    font = pygame.font.Font(None, 36)
    foodsToxic = []
    time_since_last_food = 0

    draw_lives(screen, player)

    running = True

    new_food = Food(random.randint(0, 750), 100, True)
    previous_lives = player.live
    backGroundSound = pygame.mixer.Sound('sounds/PokemonAnime.wav')
    backGroundSound.play(loops=-1, maxtime=0)

    eat_sound = pygame.mixer.Sound('sounds/PiEffect.wav')  # Sound effect for good food
    toxic_eat_sound = pygame.mixer.Sound('sounds/PokeballCatchEffects.wav')

    backGroundSound.set_volume(0.3)  # Low background music volume
    eat_sound.set_volume(1.0)  # Strong sound effect for eating
    toxic_eat_sound.set_volume(1.0)

    start_time = pygame.time.get_ticks()  # Time at the start of the game (in milliseconds)
    food_creation_delay = 2000  # Delay time of 2000 milliseconds (2 seconds)
    while running:
        # Fill the screen with the background image
        screen = pygame.display.get_surface()
        screen.blit(background_image, (0, 0))

        if player.live == 0:
            backGroundSound.stop()
            finishGameWindow = FinishGameWindow(player_data, False)
            finishGameWindow.run()  # Run the game
            running = False

        if not pygame.mixer.get_busy():  # If no sound is playing
            backGroundSound.play()

        # Event processing
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Process pygame_gui events
            manager.process_events(event)

        # Get the keys currently being pressed
        keys = pygame.key.get_pressed()

        # Make sure the player moves only if the keys are pressed
        if keys[pygame.key.key_code(player_data["left_key"])]:
            player.move_left()
        elif keys[pygame.key.key_code(player_data["right_key"])]:
            player.move_right()
        else:
            player.stop()  # Stop the player only if no key is pressed

        elapsed_time = pygame.time.get_ticks() - start_time  # Time passed since the start of the game

        if elapsed_time >= food_creation_delay:  # After 2 seconds
            # Update food
            new_food.move_down(player)
            new_food.draw(screen)
            if player.eat(new_food) == 1:
                eat_sound.play()

        # Create bad food periodically
        time_since_last_food += clock.get_time() / 1000  # Time passed since the last food

        if time_since_last_food >= 5:  # Every 5 seconds, add bad food
            time_since_last_food = 0
            new_food1 = Food(random.randint(0, 750), 100, False)  # Bad food (False)
            foodsToxic.append(new_food1)

        for food in foodsToxic:
            food.draw(screen)
            food.move_down(player)
            if player.eat(food) == 0:
                toxic_eat_sound.play()

        # Draw the player and food objects
        player.update()  # Update animation on each frame
        player.draw(screen)  # Draw the player
        draw_lives(screen, player)
        if player.live != previous_lives:
            previous_lives = player.live

        # Update the GUI
        manager.update(clock.tick(60) / 1000.0)
        player_name_text = font.render(f"Player: {player.name}", True, (0, 0, 0))
        score_text = font.render(f"Score: {player.score}", True, (0, 0, 0))
        screen.blit(player_name_text, (10, 10))
        screen.blit(score_text, (10, 40))

        # Update the display
        manager.draw_ui(screen)

        pygame.display.flip()

    pygame.quit()
