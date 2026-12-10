"""Animate Program 5-1: a person walks toward the cobot; the book's CobotSafetyMonitor sets the speed command."""
import os
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from _common import plt, load_module, GIFS

m = load_module("chapter05_cobots_safety/program_5-1_cobot_safety_monitor/cobot_safety_monitor.py", "cobot")
mon = m.CobotSafetyMonitor()
v_r = 1.2
psd = mon.compute_psd(v_r)
ds = np.concatenate([np.linspace(2.2, 0.35, 40), np.full(8, 0.35)])
hist = []
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.5, 5.4), gridspec_kw={"height_ratios": [1, 1.2]})
fig.subplots_adjust(hspace=0.5)
COL = {"NORMAL_OPERATION": "#7ee787", "SLOW_DOWN": "#f2cc60", "EMERGENCY_STOP": "#ff7b72"}

def draw(k):
    d = ds[k]
    v_cmd, status = mon.evaluate_safety_command(distance_to_human=d, current_v_r=v_r)
    hist.append((d, v_cmd, status))
    a1.clear(); a2.clear()
    a1.axvspan(0, psd, color="#ff7b72", alpha=0.25); a1.axvspan(psd, 1.5 * psd, color="#f2cc60", alpha=0.2)
    a1.plot(0, 0, "s", color="#9fb3c8", ms=22); a1.text(0, -0.55, "cobot", ha="center", color="#9fb3c8")
    a1.plot(d, 0, "o", color=COL[status], ms=18); a1.text(d, -0.55, "human", ha="center", color=COL[status])
    a1.set_xlim(-0.3, 2.4); a1.set_ylim(-1, 1); a1.set_yticks([])
    a1.set_title(f"Program 5-1  PSD = {psd:.3f} m   d = {d:.2f} m   →  {status}", pad=8, color=COL[status])
    a1.set_xlabel("distance to human [m]")
    xs = [h[0] for h in hist]; vs = [h[1] for h in hist]
    a2.plot(xs, vs, color="#56c4e6", lw=2); a2.plot(d, v_cmd, "o", color=COL[status], ms=8)
    a2.set_xlim(2.3, 0.2); a2.set_ylim(-0.1, 1.7)
    a2.set_xlabel("distance [m] (person approaching →)"); a2.set_ylabel("safe velocity command [m/s]")

anim = FuncAnimation(fig, draw, frames=len(ds), interval=120)
anim.save(os.path.join(GIFS, "viz_5_1_cobot_safety.gif"), writer=PillowWriter(fps=8))
