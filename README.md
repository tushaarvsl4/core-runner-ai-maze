# CORE RUNNER – AI Maze Escape

A Python-based maze escape game demonstrating Artificial Intelligence search algorithms through interactive gameplay.

## About the Project

CORE RUNNER is a maze-based game developed using Python and Pygame. The player navigates through a maze, collects energy cores and avoids an AI-controlled enemy.

The enemy uses two search algorithms to find a path towards the player:

- **Breadth-First Search (BFS)**
- **Depth-First Search (DFS)**

Players can switch between the algorithms and observe their exploration patterns and calculated paths.
## Screenshots

### Menu Screen
![CORE RUNNER Menu Screen](screenshots/Menu%20Screen.png.png)

### BFS Gameplay
![CORE RUNNER BFS Gameplay](screenshots/bfs_gameplay.png.png)

### DFS Gameplay
![CORE RUNNER DFS Gameplay](screenshots/dfs_gameplay.png.png)

- Interactive maze gameplay.
- Player movement using WASD or arrow keys.
- Energy collection and scoring.
- AI-controlled enemy movement.
- BFS and DFS pathfinding.
- Visualisation of explored cells and calculated paths.
- Win and game-over conditions.
- Game restart functionality.

## Technologies Used

- Python
- Pygame
- Object-Oriented Programming
- Data Structures
- Artificial Intelligence Search Algorithms

## Algorithms Implemented

### 1. Breadth-First Search (BFS)

BFS explores the maze level by level using a queue. It finds a shortest path in an unweighted maze when a path exists.

### 2. Depth-First Search (DFS)

DFS explores one direction as far as possible before backtracking. It uses a stack and does not guarantee the shortest path.

## Controls

| Key | Action |
|---|---|
| W / A / S / D | Move player |
| Arrow Keys | Move player |
| 1 | Select BFS |
| 2 | Select DFS |
| Enter | Start game |
| R | Restart after game ends |

## Installation and Setup

### Requirements

- Python 3
- Pygame
- Visual Studio Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/tushaarvsl4/core-runner-ai-maze.git
```

### 2. Open the project folder

```bash
cd core-runner-ai-maze
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment (Windows)

```cmd
.venv\Scripts\activate.bat
```

### 5. Install Pygame

```bash
python -m pip install pygame
```

### 6. Run the game

```bash
python main.py
```

## Project Structure

```text
CoreRunner/
│
├── algorithms/
│   ├── bfs.py
│   └── dfs.py
│
├── game/
│   ├── enemy.py
│   └── maze.py
│
├── main.py
├── test_bfs.py
├── .gitignore
└── README.md
```

## Learning Outcomes

This project demonstrates practical applications of:

- Artificial Intelligence search techniques.
- Queue and stack data structures.
- Python classes and objects.
- Event-driven programming.
- Grid-based pathfinding.
- Algorithm visualisation.

## Author

Developed as a Python-based AI maze game project.