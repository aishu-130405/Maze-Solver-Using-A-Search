
import heapq

def find_position(maze, symbol):
    for r in range(len(maze)):
        for c in range(len(maze[r])):
            if symbol in maze[r]:
                return (r, maze[r].index(symbol))
    return None

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(maze):
    rows = len(maze)
    cols = len(maze[0])

    start = find_position(maze, 'S')
    goal = find_position(maze, 'G')

    if start is None or goal is None:
        print("Start or Goal is missing!")
        return None

    open_list = [(heuristic(start, goal), start)]
    g_score = {start: 0}
    parent = {}
    visited = set()

    while open_list:
        _, current = heapq.heappop(open_list)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            path = []
            while current in parent:
                path.append(current)
                current = parent[current]
            path.append(start)
            return path[::-1]

        directions = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1)
        ]

        for dr, dc in directions:
            nr = current[0] + dr
            nc = current[1] + dc
            neighbor = (nr, nc)

            if (0 <= nr < rows and 0 <= nc < cols
                and maze[nr][nc] != '#'
                and neighbor not in visited):

                new_g = g_score[current] + 1

                if new_g < g_score.get(neighbor, float('inf')):
                    g_score[neighbor] = new_g
                    parent[neighbor] = current

                    f = new_g + heuristic(neighbor, goal)
                    heapq.heappush(open_list, (f, neighbor))

    return None

def display_maze(maze, path):
    result = [row[:] for row in maze]

    for r, c in path:
        if result[r][c] not in ('S', 'G'):
            result[r][c] = '*'

    print("\nSolved Maze:")
    for row in result:
        print(" ".join(row))

def get_maze():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    maze = []

    print("Enter maze row by row.")
    print("Use S = Start, G = Goal, # = Wall, . = Empty")

    for i in range(rows):
        while True:
            row = input(f"Row {i+1}: ").split()

            if len(row) == cols and all(
                cell in ('S', 'G', '#', '.') for cell in row
            ):
                maze.append(row)
                break

            print("Invalid row! Enter exactly", cols, "valid cells.")

    return maze

# Main program
maze = get_maze()

if (sum(row.count('S') for row in maze) != 1 or
    sum(row.count('G') for row in maze) != 1):
    print("Enter exactly one Start (S) and one Goal (G).")
else:
    path = astar(maze)

    if path:
        print("\nShortest path found!")
        print("Path:", path)
        print("Path length:", len(path) - 1)
        display_maze(maze, path)
    else:
        print("\nNo path available! Goal is unreachable.")
