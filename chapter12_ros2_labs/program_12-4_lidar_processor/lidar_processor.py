# Intelligent Robotics: From Fundamentals to AI Applications
# Program (12-4) — المختبر الرابع: دمج مستشعر LiDAR مع ROS 2 (Code Lab 4) (lidar_processor.py)
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class LidarProcessorNode(Node):
    def __init__(self):
        super().__init__('lidar_processor_node')
        self.subscription = self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.get_logger().info('LiDAR Processor Node Listening on /scan')

    def scan_callback(self, msg):
        valid_ranges = [r for r in msg.ranges if msg.range_min <= r <= msg.range_max]
        if valid_ranges:
            min_dist = min(valid_ranges)
            self.get_logger().info(f"Closest Obstacle Distance: {min_dist:.2f} meters")
            if min_dist < 0.5:
                self.get_logger().warn("CRITICAL: Obstacle detected within 0.5m safety margin!")

def main(args=None):
    rclpy.init(args=args)
    node = LidarProcessorNode()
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
