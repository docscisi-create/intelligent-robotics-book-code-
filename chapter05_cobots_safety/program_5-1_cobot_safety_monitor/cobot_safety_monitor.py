#!/usr/bin/env python3
# Intelligent Robotics: From Fundamentals to AI Applications
# Program (5-1) — مشروع مصغر (Mini-Project: Designing a Safety Control System)
import math

class CobotSafetyMonitor:
    def __init__(self, max_v_robot=1.5, v_human=1.6, t_r=0.08, t_h=0.1, t_s=0.2):
        self.v_r_max = max_v_robot
        self.v_h = v_human
        self.t_r = t_r
        self.t_h = t_h
        self.t_s = t_s

    def compute_psd(self, current_v_r):
        s_r = current_v_r * self.t_r
        s_h = self.v_h * self.t_h
        s_s = current_v_r * self.t_s
        return s_r + s_h + s_s + 0.10 # margin

    def evaluate_safety_command(self, distance_to_human, current_v_r):
        psd = self.compute_psd(current_v_r)
        if distance_to_human <= psd:
            return 0.0, "EMERGENCY_STOP"
        elif distance_to_human <= psd * 1.5:
            safe_v = (distance_to_human / (psd * 1.5)) * current_v_r
            return safe_v, "SLOW_DOWN"
        return self.v_r_max, "NORMAL_OPERATION"

if __name__ == '__main__':
    monitor = CobotSafetyMonitor()
    v_cmd, status = monitor.evaluate_safety_command(distance_to_human=0.45, current_v_r=1.2)
    print(f"Status: {status}, Safe Velocity Command: {v_cmd:.2f} m/s")
