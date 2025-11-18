import copy

# Example maze (same as you provided)
maze = [
    ['#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
    ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
    ['#', ' ', '#', '#', ' ', '#', '#', '#', ' ', '#'],
    ['#', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#'],
    ['#', '#', '#', ' ', '#', ' ', '#', '#', '#', '#'],
    ['#', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#'],
    ['#', ' ', '#', '#', '#', '#', '#', '#', '#', '#'],
    ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
    ['#', '#', ' ', '#', '#', '#', '#', '#', '#', '#'],
    ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
    ['#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
]

def find_shortest_path_backtrack(start, end, maze):
    """
    Backtracking (DFS) to find the shortest path from start to end.
    start, end: (row, col) tuples
    maze: 2D list where '#' are walls and ' ' are free cells

    Returns the list of coordinates for the shortest path (including start and end),
    and also marks a copy of the maze with 'X' on the path cells.
    """
    rows = len(maze)
    cols = len(maze[0])
    best_path = None
    visited = set()

    def dfs(pos, path):
        nonlocal best_path
        # Prune branches that cannot beat the current best
        if best_path is not None and len(path) >= len(best_path):
            return

        # If reached goal, update best_path
        if pos == end:
            if best_path is None or len(path) < len(best_path):
                best_path = path.copy()
            return

        i, j = pos
        # Explore four directions (up, down, left, right)
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ni, nj = i + di, j + dj
            if 0 <= ni < rows and 0 <= nj < cols and (ni, nj) not in visited and maze[ni][nj] == ' ':
                visited.add((ni, nj))
                path.append((ni, nj))
                dfs((ni, nj), path)
                # Backtrack
                path.pop()
                visited.remove((ni, nj))

    # Initialize search
    visited.add(start)
    dfs(start, [start])

    # Mark the path on a copy of the maze (so original is unchanged)
    maze_with_path = copy.deepcopy(maze)
    if best_path:
        for (i, j) in best_path:
            if maze_with_path[i][j] == ' ':
                maze_with_path[i][j] = 'X'
    return best_path, maze_with_path

# Example run
start = (1, 1)
end = (9, 8)
path, maze_marked = find_shortest_path_backtrack(start, end, maze)

if path:
    print("Shortest path length:", len(path))
    print("Path (sequence of coordinates):")
    print(path)
    print("\nMaze with path marked (X):")
    for row in maze_marked:
        print(' '.join(row))
else:
    print("No path found from", start, "to", end)
