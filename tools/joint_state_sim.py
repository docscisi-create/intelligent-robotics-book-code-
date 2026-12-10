#!/usr/bin/env python3
"""Test helper (added for the repository): publishes joint states of a 3-joint arm on
/real_robot/joint_states, standing in for the real robot in Program 6-1."""
import math
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import JointState


class JointStateSim(Node):
    def __init__(self):
        super().__init__('real_robot_sim')
        self.pub = self.create_publisher(JointState, '/real_robot/joint_states', 10)
        self.t = 0.0
        self.create_timer(0.5, self.tick)

    def tick(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = ['shoulder', 'elbow', 'wrist']
        msg.position = [round(0.5 * math.sin(self.t), 3), round(0.3 * math.cos(self.t), 3), 0.1]
        msg.velocity = [0.0, 0.0, 0.0]
        self.pub.publish(msg)
        self.t += 0.5


def main():
    rclpy.init()
    node = JointStateSim()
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
