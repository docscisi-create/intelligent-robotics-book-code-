#!/usr/bin/env python3
"""Test helper (added for the repository): publishes /odom for Program 12-8."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from nav_msgs.msg import Odometry


class OdomSim(Node):
    def __init__(self):
        super().__init__('odom_sim')
        self.pub = self.create_publisher(Odometry, '/odom', 10)
        self.x = 0.0
        self.create_timer(0.5, self.tick)

    def tick(self):
        m = Odometry()
        m.header.frame_id = 'odom'
        m.header.stamp = self.get_clock().now().to_msg()
        m.pose.pose.position.x = self.x
        m.pose.pose.orientation.w = 1.0
        self.pub.publish(m)
        self.x += 0.2


def main():
    rclpy.init()
    node = OdomSim()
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
