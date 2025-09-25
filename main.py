import pygame
from collections import deque
import heapq
import sys

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
CELL_SIZE = 40
STEP_DELAY = 100

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)


def in_bounds(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0])


def is_free(grid, r, c):
    return grid[r][c] == 0


def load_maze(filename):
    grid = []
    start = goal = None

    with open(filename, "r") as f:
        lines = [line.rstrip("\n") for line in f]

    for r, line in enumerate(lines):
        row = []
        for c, ch in enumerate(line):
            if ch == "#":
                row.append(1)
            else:
                row.append(0)

            if ch == "S":
                start = (r, c)
            elif ch == "G":
                goal = (r, c)
        grid.append(row)

    return grid, start, goal


def draw_grid(screen, grid, start, goal, visited=set(), path=set()):
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            rect = pygame.Rect(c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            if (r, c) == start:
                color = GREEN
            elif (r, c) == goal:
                color = RED
            elif (r, c) in path:
                color = YELLOW
            elif (r, c) in visited:
                color = BLUE
            elif grid[r][c] == 1:
                color = BLACK
            else:
                color = WHITE
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, (200, 200, 200), rect, 1)
    pygame.display.flip()


def bfs(grid, start, goal, screen=None):
    q = deque([start])
    visited = {start: None}

    while q:
        node = q.popleft()
        if screen:
            draw_grid(screen, grid, start, goal, visited=set(visited.keys()))
            pygame.time.delay(STEP_DELAY)
        if node == goal:
            break
        r, c = node
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if (
                in_bounds(grid, nr, nc)
                and is_free(grid, nr, nc)
                and (nr, nc) not in visited
            ):
                visited[(nr, nc)] = node
                q.append((nr, nc))

    if goal not in visited:
        return None
    path, cur = [], goal
    while cur:
        path.append(cur)
        cur = visited[cur]
    if screen:
        draw_grid(
            screen, grid, start, goal, visited=set(visited.keys()), path=set(path)
        )
    return path[::-1]


def dfs(grid, start, goal, screen=None):
    stack = [start]
    visited = {start: None}

    while stack:
        node = stack.pop()
        if screen:
            draw_grid(screen, grid, start, goal, visited=set(visited.keys()))
            pygame.time.delay(STEP_DELAY)
        if node == goal:
            break
        r, c = node
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if (
                in_bounds(grid, nr, nc)
                and is_free(grid, nr, nc)
                and (nr, nc) not in visited
            ):
                visited[(nr, nc)] = node
                stack.append((nr, nc))

    if goal not in visited:
        return None
    path, cur = [], goal
    while cur:
        path.append(cur)
        cur = visited[cur]
    if screen:
        draw_grid(
            screen, grid, start, goal, visited=set(visited.keys()), path=set(path)
        )
    return path[::-1]


def heuristic(a, b): # manhattan distance only suitable for 4 directional movement
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, start, goal, screen=None):
    pq = []
    g = {start: 0}
    parent = {start: None}
    visited = set()

    start_h = heuristic(start, goal)
    heapq.heappush(pq, (g[start] + start_h, start_h, start))

    while pq:
        f_popped, h_popped, node = heapq.heappop(pq)

        if node in visited:
            continue

        if node in g:
            current_f = g[node] + heuristic(node, goal)
            if f_popped != current_f:
                continue
        else:
            continue

        visited.add(node)

        if screen:
            draw_grid(screen, grid, start, goal, visited=visited)
            pygame.time.delay(STEP_DELAY)

        if node == goal:
            break

        r, c = node
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            neigh = (nr, nc)

            if not in_bounds(grid, nr, nc) or not is_free(grid, nr, nc):
                continue

            new_g = g[node] + 1

            if neigh not in g or new_g < g[neigh]:
                g[neigh] = new_g
                parent[neigh] = node
                h = heuristic(neigh, goal)
                f = new_g + h
                heapq.heappush(pq, (f, h, neigh))

    if goal not in parent:
        return None

    path = []
    cur = goal
    while cur:
        path.append(cur)
        cur = parent[cur]
    path.reverse()

    if screen:
        draw_grid(screen, grid, start, goal, visited=visited, path=set(path))

    return path


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python main.py <maze_file> <bfs|dfs|astar>")
        sys.exit(1)

    algo = sys.argv[2]
    if algo not in ("bfs", "dfs", "astar"):
        print("Usage: python main.py <maze_file> <bfs|dfs|astar>")
        sys.exit(1)

    maze, start, goal = load_maze(sys.argv[1])

    pygame.init()
    screen = pygame.display.set_mode(
        (len(maze[0]) * CELL_SIZE, len(maze) * CELL_SIZE)
    )
    pygame.display.set_caption("Pathfinding Visualization")

    running = True
    path = None

    if algo == "bfs":
        path = bfs(maze, start, goal, screen)
    elif algo == "dfs":
        path = dfs(maze, start, goal, screen)
    elif algo == "astar":
        path = astar(maze, start, goal, screen)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()
    sys.exit()

