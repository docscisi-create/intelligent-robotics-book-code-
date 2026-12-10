#!/usr/bin/env python3
"""Test helper (added for the repository): publishes simulated LiDAR scans on /scan.
The nearest obstacle approaches from 1.6 m to 0.3 m, then moves away again,
so the book's LiDAR nodes (Programs 12-4 and 12-8) can be tested without hardware."""
import math
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class ScanSim(Node):
    def __init__(self):
        super().__init__('scan_sim')
        self.pub = self.create_publisher(LaserScan, '/scan', 10)
        self.k = 0
        self.create_timer(0.5, self.tick)

    def tick(self):
        profile = [1.6, 1.3, 1.0, 0.8, 0.6, 0.45, 0.3, 0.45, 0.8, 1.2]
        nearest = profile[self.k % len(profile)]
        msg = LaserScan()
        msg.header.frame_id = 'laser'
        msg.angle_min, msg.angle_max = -math.pi, math.pi
        msg.angle_increment = 2 * math.pi / 360
        msg.range_min, msg.range_max = 0.12, 8.0
        msg.ranges = [nearest if abs(i - 180) < 10 else 3.0 + 0.5 * math.sin(i / 20) for i in range(360)]
        self.pub.publish(msg)
        self.k += 1


def main():
    rclpy.init()
    node = ScanSim()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass  # Ctrl+C: clean exit
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
