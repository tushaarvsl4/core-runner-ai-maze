
def dfs(maze, start, goal, return_visited=False):

    # Stack stores positions waiting to be explored
    stack = [start]

    # Track visited positions
    visited = {start}

    # Store previous positions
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

    while stack:

        # Remove the most recently added position
        current = stack.pop()

        # Record explored cell
        explored.append(current)

        # Check whether goal is reached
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

            # Add neighbour to stack
            stack.append(neighbour)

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
