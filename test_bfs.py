
from game.maze import MAZE
from algorithms.bfs import bfs
from algorithms.dfs import dfs

start = (5, 10)
goal = (1, 1)

# Test BFS
bfs_path = bfs(MAZE, start, goal)

# Test DFS
dfs_path = dfs(MAZE, start, goal)

print("\n--- BFS RESULTS ---")
print("Path:", bfs_path)
print("Path length:", len(bfs_path))

print("\n--- DFS RESULTS ---")
print("Path:", dfs_path)
print("Path length:", len(dfs_path))
