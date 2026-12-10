# Intelligent Robotics: From Fundamentals to AI Applications
# Program (10-1) — مشروع مصغر: محاكاة خلية نبضية LIF وتوليد إشارات CPG باللغة البرمجية Python (Mini-Project)
import numpy as np
# 1. LIF Neuron Simulation Parameters
tau_m = 20.0     # Memory time constant (ms)
V_rest = -70.0   # Resting potential (mV)
V_reset = -75.0  # Reset potential (mV)
V_th = -55.0     # Spike threshold (mV)
R = 10.0         # Membrane resistance (M-Ohm)
dt = 0.1         # Simulation time step (ms)
T = 100.0        # Total simulation time (ms)
steps = int(T / dt)
time = np.linspace(0, T, steps)
V = np.zeros(steps)
V[0] = V_rest
spikes = []
# Input current step starting at t=10ms
I = np.zeros(steps)
I[int(10/dt):] = 2.0  # 2.0 nA continuous current
# LIF Simulation Loop (Equation 10.3)
for t in range(1, steps):
    dV = (-(V[t-1] - V_rest) + R * I[t-1]) / tau_m * dt
    V[t] = V[t-1] + dV
    if V[t] >= V_th:
        spikes.append(time[t])
        V[t] = V_reset  # Reset membrane potential
print(f"LIF Simulation Complete: Total Spikes Generated = {len(spikes)}")
if len(spikes) > 0:
    print(f"First Spike Fired at t = {spikes[0]:.2f} ms")
# 2. CPG Oscillator Signal Generator (Equation 10.5)
t_cpg = np.linspace(0, 10, 1000)
cpg_freq = 1.5  # 1.5 Hz walking rhythm
cpg_output_left = np.sin(2 * np.pi * cpg_freq * t_cpg)
cpg_output_right = np.sin(2 * np.pi * cpg_freq * t_cpg + np.pi) # Anti-phase
print(f"CPG Generator Ready: Left & Right Leg Phase Correlation = -1.0 (Balanced Walk)")
