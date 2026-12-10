# Intelligent Robotics: From Fundamentals to AI Applications
# Program (12-3) — المختبر الثالث: إنشاء Service و Action (Code Lab 3) (battery_service.py)
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_srvs.srv import Trigger

class BatteryServiceNode(Node):
    def __init__(self):
        super().__init__('battery_service_node')
        self.srv = self.create_service(Trigger, 'check_battery', self.check_battery_callback)
        self.get_logger().info('Battery Check Service is READY on /check_battery')

    def check_battery_callback(self, request, response):
        response.success = True
        response.message = "Battery Voltage: 24.8V (88% Capacity)"
        self.get_logger().info('Served battery health status query.')
        return response

def main(args=None):
    rclpy.init(args=args)
    node = BatteryServiceNode()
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
