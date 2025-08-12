import pygame
import random

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

class Food:
    def __init__(self, x, y, pokiGood, width=30, height=30):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = (255, 0, 0)
        self.speed = 2
        self.pokiGood = pokiGood
        self.image = pygame.image.load('images/pokemon1.png') if pokiGood else pygame.image.load(
            'images/pokemonDev.png')
        self.rect = self.image.get_rect()  # Create a rect for the image to place the food

    def reset(self):
        """Reset the food position to the top of the screen."""
        self.x = random.randint(0, SCREEN_WIDTH - self.width)  # Center the food horizontally
        self.y = 0  # Start from the top

    def consume(self):
        """Handle the food being consumed (you can add more logic here)."""
        print("Food consumed!")
        self.x = -100  # Move the food off-screen after consumption

    def move_down(self, player):
        """Move the food down the screen."""
        self.y += random.randint(self.speed, 10)  # Update speed with score
        if player.score >= 5:  # Every 5 points, increase speed
            self.speed = 6
        if player.score >= 10:  # Every 10 points, increase speed
            self.speed = 10
        if self.y > SCREEN_HEIGHT:  # Reset if it falls off the screen
            self.reset()

    def draw(self, screen):
        """Draw the food on the screen."""
        screen.blit(self.image, (self.x, self.y))
