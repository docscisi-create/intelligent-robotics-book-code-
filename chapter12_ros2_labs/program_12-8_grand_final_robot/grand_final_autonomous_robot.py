#!/usr/bin/env python3
# Intelligent Robotics: From Fundamentals to AI Applications
# Program (12-8) — المشروع النهائي المتكامل للكتاب المرجعي (Grand Final Integrated Project) (grand_final_autonomous_robot.py)
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist, PoseStamped
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy
class AutonomousRobotMasterNode(Node):
    def __init__(self):
        super().__init__('autonomous_robot_master_node')

        sensor_qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=10
        )
        self.create_subscription(LaserScan, '/scan', self.lidar_callback, sensor_qos)
        self.create_subscription(Odometry, '/odom', self.odom_callback, 10)

        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.digital_twin_pub = self.create_publisher(PoseStamped, '/digital_twin/pose', 10)
        self.obstacle_distance = 10.0
        self.current_pose = PoseStamped()

        self.create_timer(0.05, self.autonomous_control_loop)
        self.get_logger().info('Grand Integrated Autonomous Robot Master Node INITIALIZED.')
    def lidar_callback(self, msg):
        valid_ranges = [r for r in msg.ranges if msg.range_min <= r <= msg.range_max]
        if valid_ranges:
            self.obstacle_distance = min(valid_ranges)
    def odom_callback(self, msg):
        self.current_pose.header = msg.header
        self.current_pose.pose = msg.pose.pose
        self.digital_twin_pub.publish(self.current_pose)
    def autonomous_control_loop(self):
        cmd = Twist()
        if self.obstacle_distance < 0.6:
            cmd.linear.x = 0.0
            cmd.angular.z = 0.5
            self.get_logger().warn(f'Obstacle at {self.obstacle_distance:.2f}m! Executing Spin Recovery.')
        else:
            cmd.linear.x = 0.4
            cmd.angular.z = 0.0
        self.cmd_vel_pub.publish(cmd)
def main(args=None):
    rclpy.init(args=args)
    node = AutonomousRobotMasterNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():  # the SIGINT handler may already have shut the context down
            rclpy.shutdown()
if __name__ == '__main__':
    main()
