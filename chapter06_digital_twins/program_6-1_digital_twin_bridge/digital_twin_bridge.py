#!/usr/bin/env python3
# Intelligent Robotics: From Fundamentals to AI Applications
# Program (6-1) — مختبر عملي (Practical Lab)
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import JointState
from geometry_msgs.msg import PoseStamped
import math

class DigitalTwinBridgeNode(Node):
    def __init__(self):
        super().__init__('digital_twin_bridge')

        # Subscriber to Real Robot Telemetry
        self.sub_real = self.create_subscription(JointState, '/real_robot/joint_states', self.real_callback, 10)

        # Publisher to Isaac Sim Virtual Twin
        self.pub_twin = self.create_publisher(JointState, '/virtual_twin/joint_commands', 10)

        self.get_logger().info('Digital Twin ROS 2 Bridge is ACTIVE.')

    def real_callback(self, msg: JointState):
        twin_msg = JointState()
        twin_msg.header.stamp = self.get_clock().now().to_msg()
        twin_msg.name = msg.name

        # Apply Sim-to-Real Calibration Offset
        twin_msg.position = [p + 0.001 for p in msg.position]
        twin_msg.velocity = msg.velocity

        self.pub_twin.publish(twin_msg)

def main(args=None):
    rclpy.init(args=args)
    node = DigitalTwinBridgeNode()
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
