
import pygame
import sys

from game.maze import MAZE, TILE_SIZE, draw_maze
from game.enemy import Enemy
from algorithms.bfs import bfs
from algorithms.dfs import dfs

pygame.init()

# Window settings
WIDTH = len(MAZE[0]) * TILE_SIZE
HEIGHT = len(MAZE) * TILE_SIZE + 90

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("CORE RUNNER - AI Maze Escape")

clock = pygame.time.Clock()
FPS = 60

# Colours
BLACK = (12, 15, 28)
YELLOW = (255, 220, 70)
WHITE = (255, 255, 255)

# AI visualisation colours
BFS_VISITED_COLOR = (40, 100, 220)
DFS_VISITED_COLOR = (150, 70, 220)
PATH_COLOR = (50, 220, 100)

# Player settings
player_row = 1
player_col = 1
player_radius = 16

# Count energy cores
total_cores = sum(row.count("E") for row in MAZE)

# Game variables
collected_cores = set()
score = 0

# Create enemy
enemy = Enemy(5, 10)

# Game state
game_state = "menu"
end_message = ""

# Enemy movement settings
enemy_move_delay = 400
last_enemy_move = pygame.time.get_ticks()

# AI mode
ai_mode = "BFS"

# Enemy path tracking
enemy_path = []
last_target_position = None
last_ai_mode = ai_mode

# AI visualisation data
ai_explored = []
visualization_path = []

# Fonts
font = pygame.font.Font(None, 30)
end_font = pygame.font.Font(None, 42)


# Draw AI visualisation
def draw_ai_visualization(explored, path, color):

    # Draw explored cells
    for row, col in explored:

        if (row, col) == (player_row, player_col):
            continue

        if (row, col) == (enemy.row, enemy.col):
            continue

        x = col * TILE_SIZE
        y = row * TILE_SIZE

        pygame.draw.rect(
            screen,
            color,
            (x + 5, y + 5, TILE_SIZE - 10, TILE_SIZE - 10),
            border_radius=6
        )

    # Draw final path
    for row, col in path:

        if (row, col) == (player_row, player_col):
            continue

        if (row, col) == (enemy.row, enemy.col):
            continue

        x = col * TILE_SIZE
        y = row * TILE_SIZE

        pygame.draw.rect(
            screen,
            PATH_COLOR,
            (x + 12, y + 12, TILE_SIZE - 24, TILE_SIZE - 24),
            border_radius=4
        )


# Draw start screen
def draw_start_screen():

    screen.fill(BLACK)

    title_font = pygame.font.Font(None, 76)
    subtitle_font = pygame.font.Font(None, 36)
    normal_font = pygame.font.Font(None, 27)

    # Title
    title = title_font.render(
        "CORE RUNNER",
        True,
        (50, 220, 255)
    )

    screen.blit(
        title,
        title.get_rect(center=(WIDTH // 2, 55))
    )

    # Subtitle
    subtitle = subtitle_font.render(
        "AI MAZE ESCAPE",
        True,
        WHITE
    )

    screen.blit(
        subtitle,
        subtitle.get_rect(center=(WIDTH // 2, 100))
    )

    # Mission briefing
    mission = normal_font.render(
        "Collect all energy cores and escape the AI enemy!",
        True,
        WHITE
    )

    screen.blit(
        mission,
        mission.get_rect(center=(WIDTH // 2, 155))
    )

    # Controls
    controls = [
        "CONTROLS",
        "W A S D / Arrow Keys - Move",
        "1 - Select BFS",
        "2 - Select DFS",
        "R - Restart after game ends"
    ]

    for index, line in enumerate(controls):

        text = normal_font.render(
            line,
            True,
            (180, 200, 220)
        )

        screen.blit(
            text,
            text.get_rect(
                center=(WIDTH // 2, 205 + index * 32)
            )
        )

    # Selected AI mode
    ai_text = subtitle_font.render(
        f"SELECTED AI: {ai_mode}",
        True,
        (150, 100, 255) if ai_mode == "DFS"
        else (50, 220, 255)
    )

    screen.blit(
        ai_text,
        ai_text.get_rect(center=(WIDTH // 2, 375))
    )

    # Start instruction
    start_text = subtitle_font.render(
        "PRESS ENTER TO START",
        True,
        YELLOW
    )

    screen.blit(
        start_text,
        start_text.get_rect(center=(WIDTH // 2, 415))
    )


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


# Reset game
def reset_game():

    global player_row, player_col
    global enemy, collected_cores, score
    global game_state, end_message
    global last_enemy_move
    global enemy_path, last_target_position, last_ai_mode
    global ai_explored, visualization_path

    # Reset player
    player_row = 1
    player_col = 1

    # Reset enemy
    enemy = Enemy(5, 10)

    # Reset energy
    collected_cores = set()
    score = 0

    # Reset game state
    game_state = "playing"
    end_message = ""

    # Reset enemy timer
    last_enemy_move = pygame.time.get_ticks()

    # Reset AI path tracking
    enemy_path = []
    last_target_position = None
    last_ai_mode = ai_mode

    # Reset AI visualisation
    ai_explored = []
    visualization_path = []


# Main game loop
running = True

while running:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Start game from menu
            if game_state == "menu" and event.key == pygame.K_RETURN:
                game_state = "playing"

            # Switch AI modes
            if event.key == pygame.K_1:

                if ai_mode != "BFS":
                    ai_mode = "BFS"
                    enemy_path = []
                    last_target_position = None
                    ai_explored = []
                    visualization_path = []

            elif event.key == pygame.K_2:

                if ai_mode != "DFS":
                    ai_mode = "DFS"
                    enemy_path = []
                    last_target_position = None
                    ai_explored = []
                    visualization_path = []

            # Restart game
            elif event.key == pygame.K_r and game_state != "playing":
                reset_game()

            # Player movement
            elif game_state == "playing" and event.key in MOVEMENT:

                row_change, col_change = MOVEMENT[event.key]

                new_row = player_row + row_change
                new_col = player_col + col_change

                # Check boundaries
                if (
                    0 <= new_row < len(MAZE)
                    and 0 <= new_col < len(MAZE[0])
                ):

                    # Check walls
                    if MAZE[new_row][new_col] != "#":

                        player_row = new_row
                        player_col = new_col

                        # Collect energy
                        if MAZE[new_row][new_col] == "E":

                            if (new_row, new_col) not in collected_cores:

                                collected_cores.add((new_row, new_col))
                                score += 10

                                # Check victory
                                if len(collected_cores) == total_cores:
                                    game_state = "won"
                                    end_message = "YOU WIN!"

                        # Check enemy collision
                        if (player_row, player_col) == (enemy.row, enemy.col):
                            game_state = "lost"
                            end_message = "GAME OVER!"

                        # Recalculate path after player moves
                        enemy_path = []
                        last_target_position = None

    # Enemy AI movement
    if game_state == "playing":

        current_time = pygame.time.get_ticks()

        if current_time - last_enemy_move >= enemy_move_delay:

            enemy_position = (enemy.row, enemy.col)
            player_position = (player_row, player_col)

            # Calculate a new path when needed
            if (
                player_position != last_target_position
                or ai_mode != last_ai_mode
                or not enemy_path
            ):

                if ai_mode == "BFS":

                    enemy_path, ai_explored = bfs(
                        MAZE,
                        enemy_position,
                        player_position,
                        return_visited=True
                    )

                else:

                    enemy_path, ai_explored = dfs(
                        MAZE,
                        enemy_position,
                        player_position,
                        return_visited=True
                    )

                # Keep complete path for visualisation
                visualization_path = enemy_path.copy()

                last_target_position = player_position
                last_ai_mode = ai_mode

            # Follow stored path
            if len(enemy_path) > 1:

                enemy.move_to(enemy_path[1])

                enemy_path = enemy_path[1:]

            last_enemy_move = current_time

            # Check enemy collision
            if (enemy.row, enemy.col) == (player_row, player_col):
                game_state = "lost"
                end_message = "GAME OVER!"

    # DRAWING SECTION

    if game_state == "menu":

        # Display start screen
        draw_start_screen()

    else:

        # Draw background
        screen.fill(BLACK)

        # Draw maze
        draw_maze(screen, collected_cores)

        # Draw AI search visualisation
        visual_color = (
            BFS_VISITED_COLOR
            if ai_mode == "BFS"
            else DFS_VISITED_COLOR
        )

        draw_ai_visualization(
            ai_explored,
            visualization_path,
            visual_color
        )

        # Draw player
        player_x = player_col * TILE_SIZE + TILE_SIZE // 2
        player_y = player_row * TILE_SIZE + TILE_SIZE // 2

        pygame.draw.circle(
            screen,
            YELLOW,
            (player_x, player_y),
            player_radius
        )

        # Draw enemy
        enemy.draw(screen, TILE_SIZE)

        # Draw score
        score_text = font.render(
            f"Energy: {score}/{total_cores * 10}",
            True,
            WHITE
        )

        screen.blit(score_text, (10, HEIGHT - 70))

        # Display AI mode
        ai_text = font.render(
            f"AI Mode: {ai_mode} | 1: BFS  2: DFS",
            True,
            WHITE
        )

        screen.blit(ai_text, (10, HEIGHT - 40))

        # Display game-ending message
        if game_state in ("won", "lost"):

            message_text = end_font.render(
                end_message,
                True,
                YELLOW if game_state == "won" else (255, 80, 80)
            )

            message_rect = message_text.get_rect(
                center=(WIDTH // 2, HEIGHT // 2)
            )

            background_rect = message_rect.inflate(40, 30)

            pygame.draw.rect(
                screen,
                BLACK,
                background_rect,
                border_radius=10
            )

            screen.blit(message_text, message_rect)

            restart_text = font.render(
                "Press R to restart",
                True,
                WHITE
            )

            restart_rect = restart_text.get_rect(
                center=(WIDTH // 2, HEIGHT // 2 + 50)
            )

            screen.blit(restart_text, restart_rect)

    pygame.display.flip()
    clock.tick(FPS)


pygame.quit()
sys.exit()
