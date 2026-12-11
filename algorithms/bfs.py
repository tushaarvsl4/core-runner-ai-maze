
from collections import deque


def bfs(maze, start, goal, return_visited=False):

    # Queue stores positions waiting to be explored
    queue = deque([start])

    # Track visited positions
    visited = {start}

    # Store the previous position of each cell
    parent = {start: None}

    # Record exploration order
    explored = []

    # Possible movement directions
    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    while queue:

        # Remove the first position
        current = queue.popleft()

        # Record explored cell
        explored.append(current)

        # Check whether we reached the goal
        if current == goal:
            break

        row, col = current

        # Explore neighbouring cells
        for row_change, col_change in directions:

            new_row = row + row_change
            new_col = col + col_change

            neighbour = (new_row, new_col)

            # Check maze boundaries
            if not (
                0 <= new_row < len(maze)
                and 0 <= new_col < len(maze[0])
            ):
                continue

            # Ignore walls and visited cells
            if maze[new_row][new_col] == "#":
                continue

            if neighbour in visited:
                continue

            # Mark as visited
            visited.add(neighbour)

            # Remember previous position
            parent[neighbour] = current

            # Add neighbour to queue
            queue.append(neighbour)

    # Reconstruct path
    path = []

    if goal in parent:

        current = goal

        while current is not None:
            path.append(current)
            current = parent[current]

        path.reverse()

    # Return both results when requested
    if return_visited:
        return path, explored

    return path
