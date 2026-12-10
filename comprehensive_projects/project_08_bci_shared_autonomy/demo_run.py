# Demo driver (added for the repository): blends a noisy BCI command with an autonomous planner command
import numpy as np
import shared_autonomy_blend as sab
sab.np = np  # the book snippet uses numpy without importing it

u_auto = [0.4, 0.0]                       # planner: go straight at 0.4 m/s
rng = np.random.default_rng(3)
for k, alpha in enumerate([1.0, 0.7, 0.5, 0.3, 0.0]):
    u_bci = [0.25 + 0.05 * rng.standard_normal(), 0.35 + 0.05 * rng.standard_normal()]  # decoded P300 "turn left"
    u = sab.blend_control(u_bci, u_auto, alpha=alpha)
    print(f"alpha={alpha:.1f}  u_bci=[{u_bci[0]:.2f}, {u_bci[1]:.2f}]  u_auto={u_auto}  ->  u=[{u[0]:.2f} m/s, {u[1]:.2f} rad/s]")
