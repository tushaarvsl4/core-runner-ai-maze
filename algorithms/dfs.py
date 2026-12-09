
def dfs(maze, start, goal):

    # Stack stores positions waiting to be explored
    stack = [start]

    # Track visited positions
    visited = {start}

    # Store previous positions
    parent = {start: None}

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    while stack:

        # Remove the most recently added position
        current = stack.pop()

        if current == goal:
            break

        row, col = current

        for row_change, col_change in directions:

            new_row = row + row_change
            new_col = col + col_change

            neighbour = (new_row, new_col)

            if not (
                0 <= new_row < len(maze)
                and 0 <= new_col < len(maze[0])
            ):
                continue

            if maze[new_row][new_col] == "#":
                continue

            if neighbour in visited:
                continue

            visited.add(neighbour)
            parent[neighbour] = current
            stack.append(neighbour)

    if goal not in parent:
        return []

    # Reconstruct the path
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    return path
