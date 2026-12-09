
import pygame

# Maze layout
# # = Wall
# . = Empty path
# P = Player starting position
# E = Energy core

MAZE = [
    "############",
    "#P...#.....#",
    "#.#..#..##.#",
    "#.#.....#..#",
    "#.####..#..#",
    "#......E...#",
    "############"
]

TILE_SIZE = 50

WALL_COLOR = (35, 90, 180)
PATH_COLOR = (12, 15, 28)
CORE_COLOR = (255, 220, 70)


def draw_maze(screen, collected_cores):

    for row_index, row in enumerate(MAZE):

        for col_index, tile in enumerate(row):

            x = col_index * TILE_SIZE
            y = row_index * TILE_SIZE

            # Draw walls
            if tile == "#":
                pygame.draw.rect(
                    screen,
                    WALL_COLOR,
                    (x, y, TILE_SIZE, TILE_SIZE)
                )

            # Draw corridors
            else:
                pygame.draw.rect(
                    screen,
                    PATH_COLOR,
                    (x, y, TILE_SIZE, TILE_SIZE)
                )

            # Draw energy core only if not collected
            if tile == "E" and (row_index, col_index) not in collected_cores:

                pygame.draw.circle(
                    screen,
                    CORE_COLOR,
                    (x + TILE_SIZE // 2, y + TILE_SIZE // 2),
                    10
                )
