from importlib import import_module

import pygame
from Ball import Food


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PLAYER_HEIGHT = 64
PLAYER_WIDTH = 64
PLAYER_COLOR = (0, 128, 255)

def get_image(sheet, width, height, x, y):
    """Cuts a frame from the sprite sheet."""
    image = pygame.Surface((width, height), pygame.SRCALPHA).convert_alpha()
    image.blit(sheet, (0, 0), (x * width, y * height, width, height))  # Cuts the image using coordinates
    return image

class Player:
    def __init__(self, name, x, y, sprite_sheet):
        self.x = x
        self.y = y
        self.name = name
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.speed = 5
        self.color = PLAYER_COLOR
        self.score = 0
        self.live = 3
        self.frames_right = [get_image(sprite_sheet, 64, 64, i, 0) for i in range(6)]  # Moving right
        self.frames_left = [pygame.transform.flip(frame, True, False) for frame in self.frames_right]  # Moving left
        self.current_frame = 0  # Current frame index
        self.frame_speed = 100  # Animation speed (in milliseconds between frames)
        self.last_frame_time = pygame.time.get_ticks()  # Time the animation last changed
        self.facing_right = True  # Default - player faces right
        self.is_moving = False  # Whether the player is moving


    def updateAnimation(self):
        """Update the player's animation"""
        current_time = pygame.time.get_ticks()
        if current_time - self.last_frame_time > self.frame_speed:
            if self.is_moving:  # If the player is moving
                self.current_frame = (self.current_frame + 1) % len(self.frames_right)
            self.last_frame_time = current_time  # Update the time

    def move_left(self):
        """Move the player to the left."""
        self.x -= self.speed
        self.facing_right = False  # The player faces left
        self.is_moving = True  # The player is moving
        if self.x < 0:  # Keep the player within the screen bounds
            self.x = 0
        self.updateAnimation()  # Update the animation when moving left

    def move_right(self):
        """Move the player to the right."""
        self.x += self.speed
        self.facing_right = True  # The player faces right
        self.is_moving = True  # The player is moving
        if self.x > SCREEN_WIDTH - self.width:  # Keep the player within the screen bounds
            self.x = SCREEN_WIDTH - self.width
        self.updateAnimation()  # Update the animation when moving right

    def stop(self):
        """When the player stops moving."""
        self.is_moving = False  # The player is not moving
        self.current_frame = 0  # Set the player to the first frame

    def eat(self, food):
        """Simulate the player eating food."""
        if self.x < food.x + food.width and self.x + self.width > food.x and self.y < food.y + food.height and self.y + self.height > food.y and food.pokiGood:
            print("Player has eaten the good food!")
            self.score += 1
            food.consume()  # Assume food has a method to be consumed
            return 1
        elif self.x < food.x + food.width and self.x + self.width > food.x and self.y < food.y + food.height and self.y + self.height > food.y and food.pokiGood == False:
            print("Player has eaten the bad food!")
            self.live -= 1
            food.consume()  # Assume food has a method to be consumed
            return 0

    def draw(self, screen):
        """Draw the player on the screen."""
        self.updateAnimation()  # Always update the animation
        if self.facing_right:
            screen.blit(self.frames_right[self.current_frame], (self.x, self.y))
        else:
            screen.blit(self.frames_left[self.current_frame], (self.x, self.y))

    def update(self):
        """Update the animation every time the player moves"""
        self.updateAnimation()
