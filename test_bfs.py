
from game.maze import MAZE
from algorithms.dfs import dfs

# Enemy's current position
start = (5, 10)

# Player's starting position
goal = (1, 1)

# Find a path using DFS
path = dfs(MAZE, start, goal)

print("DFS path:", path)
print("Path length:", len(path))
print("Start:", path[0] if path else None)
print("Goal:", path[-1] if path else None)
