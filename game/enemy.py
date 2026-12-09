
import pygame


class Enemy:

    def __init__(self, row, col):

        # Enemy grid position
        self.row = row
        self.col = col

        # Enemy appearance
        self.radius = 16
        self.color = (50, 220, 255)

    def move_to(self, position):

        # Update enemy grid position
        self.row = position[0]
        self.col = position[1]

    def draw(self, screen, tile_size):

        x = self.col * tile_size + tile_size // 2
        y = self.row * tile_size + tile_size // 2

        pygame.draw.circle(
            screen,
            self.color,
            (x, y),
            self.radius
        )
