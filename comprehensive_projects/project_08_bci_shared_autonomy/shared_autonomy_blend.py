# Intelligent Robotics: From Fundamentals to AI Applications
# Program (P-8) — كرسي متحرك روبوتي يُوجَّه بواجهة دماغ وحاسوب (P300)
# Shared Autonomy Blending Equation
def blend_control(u_bci, u_autonomous, alpha=0.7):
    return alpha * np.array(u_bci) + (1.0 - alpha) * np.array(u_autonomous)
