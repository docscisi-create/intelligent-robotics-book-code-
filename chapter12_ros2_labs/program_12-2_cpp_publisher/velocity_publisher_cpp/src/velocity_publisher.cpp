// Intelligent Robotics: From Fundamentals to AI Applications
// Program (12-2) — المختبر الثاني: إنشاء Publisher و Subscriber باستخدام C++ (Code Lab 2) (velocity_publisher.cpp)
#include <chrono>
#include <memory>
#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/twist.hpp"

using namespace std::chrono_literals;

class VelocityPublisher : public rclcpp::Node {
public:
  VelocityPublisher() : Node("velocity_publisher_node") {
    publisher_ = this->create_publisher<geometry_msgs::msg::Twist>("cmd_vel", 10);
    timer_ = this->create_wall_timer(500ms, std::bind(&VelocityPublisher::publish_velocity, this));
    RCLCPP_INFO(this->get_logger(), "C++ Velocity Publisher Node initialized.");
  }

private:
  void publish_velocity() {
    auto message = geometry_msgs::msg::Twist();
    message.linear.x = 0.5;   // 0.5 m/s forward
    message.angular.z = 0.2;  // 0.2 rad/s turn
    publisher_->publish(message);
    RCLCPP_INFO(this->get_logger(), "Published cmd_vel: Linear X=%.2f, Angular Z=%.2f", message.linear.x, message.angular.z);
  }
  rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char * argv[]) {
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<VelocityPublisher>());
  rclcpp::shutdown();
  return 0;
}
