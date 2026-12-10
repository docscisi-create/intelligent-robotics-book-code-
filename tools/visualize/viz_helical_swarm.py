"""Animate Program 11-1: a helical microrobot advancing at the program's computed speed, and the swarm potential U(r)."""
import os
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from _common import plt, run_script, GIFS

g = run_script("chapter11_microrobotics/program_11-1_helical_propulsion_swarm/helical_propulsion_swarm.py")
v = g["v_helical"]; r = g["r"]; U = g["U_swarm"]; sigma = g["sigma"]
r_eq = 2 ** (1 / 6) * sigma
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.5, 4.2))
fig.subplots_adjust(wspace=0.3)
T = 2.0   # seconds of motion
F = 40

def draw(k):
    tt = T * k / (F - 1)
    x = v * tt * 1e6   # micrometres
    a1.clear(); a2.clear()
    s = np.linspace(0, 30, 300)
    phase = 2 * np.pi * g["freq"] * tt
    a1.plot(x - 30 + s, 3 * np.sin(2 * np.pi * s / (g["pitch"] * 1e6) + phase), color="#56c4e6", lw=2.5)
    a1.plot(x, 0, "o", color="#e7c66b", ms=10)
    a1.set_xlim(-35, 110); a1.set_ylim(-12, 12)
    a1.set_title(f"Helical microrobot   v = {v*1e6:.2f} µm/s", pad=8)
    a1.set_xlabel(f"position [µm]   t = {tt:.2f} s")
    a2.plot(r * 1e6, U, color="#7ee787")
    j = int((len(r) - 1) * min(1, k / (F * 0.7)))
    a2.plot(r[j] * 1e6, U[j], "o", color="#ff7b72", ms=8)
    a2.axvline(r_eq * 1e6, color="#e7c66b", ls="--", lw=1)
    a2.text(r_eq * 1e6 + 0.2, U.min() * 0.6, "equilibrium\n2^(1/6)·σ", color="#e7c66b", fontsize=8)
    a2.set_ylim(U.min() * 1.4, abs(U.min()) * 2.5)
    a2.set_title("Swarm cohesion potential U(r)", pad=8); a2.set_xlabel("distance r [µm]"); a2.set_ylabel("U [J]")

anim = FuncAnimation(fig, draw, frames=list(range(F)) + [F - 1] * 6, interval=100)
anim.save(os.path.join(GIFS, "viz_11_1_helical_swarm.gif"), writer=PillowWriter(fps=10))
