
import pygame
import sys

from game.maze import MAZE, TILE_SIZE, draw_maze
from game.enemy import Enemy
from algorithms.bfs import bfs

pygame.init()

# Window settings
WIDTH = len(MAZE[0]) * TILE_SIZE
HEIGHT = len(MAZE) * TILE_SIZE + 50

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("CORE RUNNER - AI Maze Escape")

clock = pygame.time.Clock()
FPS = 60

# Colours
BLACK = (12, 15, 28)
YELLOW = (255, 220, 70)
WHITE = (255, 255, 255)

# Player settings
player_row = 1
player_col = 1
player_radius = 16

# Find starting position and energy cores
collected_cores = set()
total_cores = 0

for row_index, row in enumerate(MAZE):
    for col_index, tile in enumerate(row):

        if tile == "P":
            player_row = row_index
            player_col = col_index

        elif tile == "E":
            total_cores += 1
def reset_game():

    global player_row, player_col
    global enemy, collected_cores, score
    global game_state, end_message
    global last_enemy_move

    # Reset player position
    player_row = 1
    player_col = 1

    # Reset enemy position
    enemy = Enemy(5, 10)

    # Reset collected energy
    collected_cores = set()
    score = 0

    # Reset game state
    game_state = "playing"
    end_message = ""

    # Reset enemy movement timer
    last_enemy_move = pygame.time.get_ticks()
enemy = Enemy(5, 10)

score = 0
# Game state
game_state = "playing"

# Game ending message
end_message = ""

# AI enemy movement settings
enemy_move_delay = 400
last_enemy_move = pygame.time.get_ticks()

font = pygame.font.Font(None, 30)
end_font = pygame.font.Font(None, 42)

# Movement directions
MOVEMENT = {
    pygame.K_UP: (-1, 0),
    pygame.K_DOWN: (1, 0),
    pygame.K_LEFT: (0, -1),
    pygame.K_RIGHT: (0, 1),

    pygame.K_w: (-1, 0),
    pygame.K_s: (1, 0),
    pygame.K_a: (0, -1),
    pygame.K_d: (0, 1)
}

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
                    # Restart game after winning or losing
        # Restart game after winning or losing
if event.type == pygame.KEYDOWN:

    if event.key == pygame.K_r and game_state != "playing":
        reset_game()

       # Handle player movement only while the game is active
        if game_state == "playing" and event.type == pygame.KEYDOWN:

            if event.key in MOVEMENT:

                row_change, col_change = MOVEMENT[event.key]

                new_row = player_row + row_change
                new_col = player_col + col_change

                # Check maze boundaries
                if (
                    0 <= new_row < len(MAZE)
                    and 0 <= new_col < len(MAZE[0])
                ):

                    # Check whether the destination is a wall
                    if MAZE[new_row][new_col] != "#":

                        player_row = new_row
                        player_col = new_col

                        # Check for energy collection
                        if MAZE[new_row][new_col] == "E":

                            if (new_row, new_col) not in collected_cores:

                                collected_cores.add((new_row, new_col))
                                score += 10
                                 # Check whether all energy cores are collected
                                if len(collected_cores) == total_cores:
                                    game_state = "won"
                                    end_message = "YOU WIN! All energy cores collected!"
   # AI ENEMY MOVEMENT USING BFS
if game_state == "playing":

    current_time = pygame.time.get_ticks()

    if current_time - last_enemy_move >= enemy_move_delay:

        enemy_position = (enemy.row, enemy.col)
        player_position = (player_row, player_col)

        # Calculate the shortest path to the player
        path = bfs(MAZE, enemy_position, player_position)

        # Move one tile along the path
        if len(path) > 1:
            enemy.move_to(path[1])

        last_enemy_move = current_time
            # Check whether the enemy catches the player
    if (enemy.row, enemy.col) == (player_row, player_col):
        game_state = "lost"
        end_message = "GAME OVER! The enemy caught you!"
    # Draw background
    screen.fill(BLACK)

    # Draw maze
    draw_maze(screen, collected_cores)

    # Calculate player screen position
    player_x = player_col * TILE_SIZE + TILE_SIZE // 2
    player_y = player_row * TILE_SIZE + TILE_SIZE // 2

    # Draw player
    pygame.draw.circle(
        screen,
        YELLOW,
        (player_x, player_y),
        player_radius
    )
    enemy.draw(screen, TILE_SIZE)

    # Draw score
    score_text = font.render(
        f"Energy: {score}/{total_cores * 10}",
        True,
        WHITE
    )

    screen.blit(score_text, (10, HEIGHT - 40))
        # Display victory or game-over message
    if game_state != "playing":

        message_text = end_font.render(
            end_message,
            True,
            YELLOW if game_state == "won" else (255, 80, 80)
        )

        message_rect = message_text.get_rect(
            center=(WIDTH // 2, HEIGHT // 2)
        )

        # Dark background behind the message
        background_rect = message_rect.inflate(40, 30)

        pygame.draw.rect(
            screen,
            BLACK,
            background_rect,
            border_radius=10
        )

        screen.blit(message_text, message_rect)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
