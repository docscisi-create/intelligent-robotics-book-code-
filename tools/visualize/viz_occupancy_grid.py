"""Animate Program 4-1: the book's OccupancyGridMap built ray by ray from the simulated 360° LiDAR scan."""
import os
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from _common import plt, load_module, GIFS

m = load_module("chapter04_slam_control/program_4-1_occupancy_grid_map/occupancy_grid_map.py", "ogm")
grid = m.OccupancyGridMap(size_x=10.0, size_y=10.0, resolution=0.1)
robot = [5.0, 5.0, 0.0]
angles = np.linspace(0, 2 * np.pi, 360)
dists = 3.0 + 0.5 * np.sin(angles * 4)       # identical to the program's simulated room
STEP = 12
fig, ax = plt.subplots(figsize=(6, 6))

def draw(k):
    lo, hi = k * STEP, min((k + 1) * STEP, 360)
    for a, d in zip(angles[lo:hi], dists[lo:hi]):
        grid.update_ray(robot, a, d)
    P = grid.get_probability_map()
    ax.clear()
    ax.imshow(P.T, origin="lower", extent=[0, 10, 0, 10], cmap="magma", vmin=0, vmax=1)
    for a, d in zip(angles[lo:hi], dists[lo:hi]):
        ax.plot([5, 5 + d * np.cos(a)], [5, 5 + d * np.sin(a)], color="#56c4e6", lw=0.6, alpha=0.8)
    ax.plot(5, 5, "o", color="#7ee787", ms=9)
    ax.set_title(f"Program 4-1  Occupancy grid (log-odds)   rays: {hi}/360", pad=10)
    ax.set_xlabel("x [m]"); ax.set_ylabel("y [m]"); ax.grid(False)

frames = list(range(30)) + [29] * 6
anim = FuncAnimation(fig, draw, frames=frames, interval=150)
anim.save(os.path.join(GIFS, "viz_4_1_occupancy_grid.gif"), writer=PillowWriter(fps=7))
