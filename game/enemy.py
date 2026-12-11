
import pygame
from algorithms.bfs import bfs


class Enemy:

    def __init__(self, row, col):

        # Enemy grid position
        self.row = row
        self.col = col

        # Enemy appearance
        self.radius = 16
        self.color = (50, 220, 255)

        # Enemy movement speed
        self.move_delay = 500
        self.last_move_time = 0

    def move_to(self, position):

        # Update enemy grid position
        self.row = position[0]
        self.col = position[1]

    def chase_player(self, maze, player_position):

        current_position = (self.row, self.col)

        # Find the shortest path to the player
        path = bfs(maze, current_position, player_position)

        # Move one step along the path
        if len(path) > 1:
            self.move_to(path[1])

    def draw(self, screen, tile_size):

        x = self.col * tile_size + tile_size // 2
        y = self.row * tile_size + tile_size // 2

        pygame.draw.circle(
            screen,
            self.color,
            (x, y),
            self.radius
        )
