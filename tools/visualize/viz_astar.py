"""Animate Program 3-1 (A* planner): the order in which the book's AStarPlanner expands cells, then the path."""
import heapq
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from _common import plt, load_module, GIFS
import os

m = load_module("chapter03_planning/program_3-1_astar_planner/astar_planner.py", "astar")
grid = [[0, 0, 0, 0, 0], [1, 1, 0, 1, 0], [0, 0, 0, 1, 0], [0, 1, 0, 0, 0]]   # same map as the program
start, goal = (0, 0), (3, 4)

expanded = []
_pop = heapq.heappop
def spy(h):
    item = _pop(h)
    expanded.append(item[1])
    return item
m.heapq.heappop = spy
planner = m.AStarPlanner(grid, start, goal)
path = planner.solve()
m.heapq.heappop = _pop
print("expanded:", expanded)
print("path:", path)

G = np.array(grid)
fig, ax = plt.subplots(figsize=(6, 5.2))
frames = len(expanded) + len(path) + 8

def draw(k):
    ax.clear()
    ax.set_title("Program 3-1  A* on the book's grid map", pad=10)
    img = np.zeros((*G.shape, 3)) + np.array([0.12, 0.16, 0.21])
    img[G == 1] = [0.45, 0.13, 0.13]
    for (r, c) in expanded[:min(k, len(expanded))]:
        img[r, c] = [0.16, 0.36, 0.55]
    ax.imshow(img, origin="upper")
    if k > len(expanded):
        n = k - len(expanded)
        pts = path[:n]
        ax.plot([c for r, c in pts], [r for r, c in pts], "-o", color="#e7c66b", lw=3, ms=8)
    ax.text(start[1], start[0], "S", ha="center", va="center", color="#7ee787", fontsize=16, weight="bold")
    ax.text(goal[1], goal[0], "G", ha="center", va="center", color="#ff7b72", fontsize=16, weight="bold")
    ax.set_xticks(range(G.shape[1])); ax.set_yticks(range(G.shape[0]))
    ax.set_xlabel("column"); ax.set_ylabel("row")
    ax.text(0.0, -0.13, f"expanded nodes: {min(k, len(expanded))}   " + (f"path length: {len(path)} cells" if k > len(expanded) else ""),
            transform=ax.transAxes, color="#9fb3c8")
    ax.grid(False)

anim = FuncAnimation(fig, draw, frames=frames, interval=450)
anim.save(os.path.join(GIFS, "viz_3_1_astar.gif"), writer=PillowWriter(fps=2.2))
