# Demo driver (added for the repository): feeds simulated range scans to scan_and_steer()
import math
import time
from obstacle_avoidance import scan_and_steer

for step in range(12):
    # an obstacle approaches the front of the robot, then the robot turns away
    front = 2.0 - 0.2 * step if step < 9 else 1.6
    scan = [front] + [2.5 + 0.3 * math.sin(k) for k in range(1, 36)]
    cmd = scan_and_steer(scan)
    time.sleep(0.25)  # 4 Hz control loop
    print(f"t={step*0.25:4.2f}s  min_range={min(scan):.2f} m  ->  v={cmd['linear_velocity']:.1f} m/s, w={cmd['angular_velocity']:.1f} rad/s")
