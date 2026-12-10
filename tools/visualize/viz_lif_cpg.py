"""Animate Program 10-1: membrane potential of the book's LIF neuron and the two CPG leg signals."""
import os
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from _common import plt, run_script, GIFS

g = run_script("chapter10_bci_neuromorphic/program_10-1_lif_neuron_cpg/lif_neuron_cpg.py")
t, V, spikes = g["time"], g["V"], g["spikes"]
tc, L, R = g["t_cpg"], g["cpg_output_left"], g["cpg_output_right"]
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.5, 5.6))
fig.subplots_adjust(hspace=0.45)
N = 50

def draw(k):
    n = int(len(t) * (k + 1) / N); nc = int(len(tc) * (k + 1) / N)
    a1.clear(); a2.clear()
    a1.plot(t[:n], V[:n], color="#56c4e6", lw=1.6)
    a1.axhline(g["V_th"], color="#ff7b72", ls="--", lw=1); a1.text(1, g["V_th"] + 0.8, "threshold -55 mV", color="#ff7b72", fontsize=8)
    for s in [s for s in spikes if s <= t[n - 1]]:
        a1.axvline(s, color="#e7c66b", lw=1.2, alpha=0.9)
    a1.set_xlim(0, 100); a1.set_ylim(-78, -50)
    a1.set_title(f"Program 10-1  LIF neuron   spikes so far: {sum(s <= t[n-1] for s in spikes)}", pad=8)
    a1.set_xlabel("time [ms]"); a1.set_ylabel("V [mV]")
    a2.plot(tc[:nc], L[:nc], color="#7ee787", label="left leg"); a2.plot(tc[:nc], R[:nc], color="#d2a8ff", label="right leg")
    a2.set_xlim(0, 10); a2.set_ylim(-1.3, 1.3); a2.legend(loc="upper right", fontsize=8, facecolor="#0b1118")
    a2.set_title("CPG oscillators 1.5 Hz, anti-phase", pad=8); a2.set_xlabel("time [s]")

anim = FuncAnimation(fig, draw, frames=list(range(N)) + [N - 1] * 8, interval=100)
anim.save(os.path.join(GIFS, "viz_10_1_lif_cpg.gif"), writer=PillowWriter(fps=10))
