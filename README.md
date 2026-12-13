# Maze Solver Using A* Search Algorithm

## Project Description
This project solves a maze using the A* Search Algorithm. It finds the shortest path from the starting point to the goal while avoiding walls and obstacles.

## Objectives
- Create a maze using a 2D grid.
- Find the shortest path from Start to Goal.
- Avoid obstacles and walls.
- Display the solved maze.

## Technologies Used
- Python
- A* Search Algorithm

## Features
- Finds the shortest path.
- Avoids blocked cells.
- Displays the final path.
- Handles unreachable goals.

## Symbols Used
- `S` – Starting Point
- `G` – Goal Point
- `#` – Wall
- `.` – Empty Path
- `*` – Shortest Path

## Algorithm
A* uses the formula:

`f(n) = g(n) + h(n)`

- `g(n)` – Cost from the start.
- `h(n)` – Estimated distance to the goal.

## How to Run

1. Install Python.
2. Save the code as `maze_solver.py`.
3. Open the terminal.
4. Run the command:

```bash
python maze_solver.py
```

## Output
The program displays the shortest path from the starting point to the goal.

## Conclusion
This project demonstrates how the A* Search Algorithm finds the shortest path in a maze efficiently.
