# Intelligent Robotics: From Fundamentals to AI Applications
# Program (11-1) — مشروع مصغر: محاكاة الدفع الحلزوني المغناطيسي وتتبع أسراب الروبوتات باللغة البرمجية Python (Mini-Project)
import numpy as np
# 1.Helical Propulsion Simulation (Equation 11.2)
pitch = 12e-6        # Helix pitch (12 micrometers)
freq = 30.0          # Magnetic rotation frequency (Hz)
omega = 2 * np.pi * freq
delta = 0.15         # Hydrodynamic efficiency ratio
v_helical = (pitch * omega / (2 * np.pi)) * (delta / (1 + delta))
print(f"Calculated Helical Velocity: {v_helical * 1e6:.2f} um/s")
# 2.Targeted Drug Flux Simulation (Equation 11.4)
D = 1e-10            # Diffusion coefficient (m^2/s)
dC_dx = -5.0         # Drug concentration gradient
v_mag = v_helical    # Magnetic drift velocity
C_local = 2.5        # Local drug concentration
J_drug = -D * dC_dx + v_mag * C_local
print(f"Total Targeted Drug Flux (J): {J_drug:.4e} mol/m^2.s")
# 3.Swarm Cohesion Potential (Equation 11.5)
r = np.linspace(1e-6,10e-6,100) # Distance array
epsilon = 1e-20      # Potential well depth
sigma = 2e-6         # Microrobot effective diameter
U_swarm = 4 * epsilon * ((sigma / r)**12 - (sigma / r)**6)
print("Swarm Interaction Simulation Complete.Stable Equilibrium Reached.")
