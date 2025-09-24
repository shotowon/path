# Pathfinding Visualization (BFS, DFS, A\*)

This project is a simple **grid-based pathfinding visualizer** built with **Python** and **Pygame**.
It demonstrates how **BFS**, **DFS**, and **A\*** explore a maze step by step until they find the goal.

---

## 📦 Requirements

* Python **3.8+**
* [Pygame](https://www.pygame.org/)

Install dependencies for pip:

```bash
pip install pygame
```

Install dependencies for uv:

```bash
uv sync
```

---

## 📂 Maze File Format

Maze is defined as a plain text file where:

* `#` → Wall
* `.` → Empty space
* `S` → Start
* `G` → Goal

Example (`4x4.maze`):

```
####
S.#G
#...
####
```

---

## 🚀 How to Run

Usage:

```bash
python main.py <maze_file> <algorithm>
```

or

```bash
uv run python main.py <maze_file> <algorithm>
```

Algorithms:

* `bfs` → Breadth-First Search
* `dfs` → Depth-First Search
* `astar` → A\* Search

Example:

```bash
python main.py 4x4.maze bfs
python main.py 4x4.maze dfs
python main.py 4x4.maze astar
```

---

## 🎨 Visualization

* 🟩 **Green** → Start
* 🟥 **Red** → Goal
* ⬛ **Black** → Wall
* 🟦 **Blue** → Visited nodes (explored)
* 🟨 **Yellow** → Final path

Each algorithm explores differently:

* **BFS** expands level by level (shortest path guaranteed).
* **DFS** dives deep along one path before backtracking.
* **A\*** uses a heuristic (Manhattan distance) to guide the search efficiently.

---

## 📌 Notes

* Currently supports **4-directional movement** (up, down, left, right).
