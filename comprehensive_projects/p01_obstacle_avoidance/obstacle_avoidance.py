# Intelligent Robotics: From Fundamentals to AI Applications
# Program (P-1) — روبوت متنقل يتفادى العوائق تلقائياً
# Basic Obstacle Avoidance Loop
def scan_and_steer(range_data):
    min_dist = min(range_data)
    if min_dist < 0.5: # 50 cm safety limit
        return {'linear_velocity': 0.0, 'angular_velocity': 0.5} # Turn in-place
    return {'linear_velocity': 0.3, 'angular_velocity': 0.0} # Drive forward
