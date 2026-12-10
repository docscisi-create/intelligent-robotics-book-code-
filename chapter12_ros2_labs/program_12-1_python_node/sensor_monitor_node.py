# Intelligent Robotics: From Fundamentals to AI Applications
# Program (12-1) — المختبر الأول: إنشاء عقدة ROS 2 Node باستخدام Python (Code Lab 1) (sensor_monitor_node.py)
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

class SensorMonitorNode(Node):
    def __init__(self):
        super().__init__('sensor_monitor_node')
        self.timer_ = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Sensor Monitor Node initialized.')

    def timer_callback(self):
        self.get_logger().info('Reading sensor metrics... Status: All systems NOMINAL.')

def main(args=None):
    rclpy.init(args=args)
    node = SensorMonitorNode()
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
