# Intelligent Robotics: From Fundamentals to AI Applications
# Program (P-3) — بناء الخريطة وتحديد الموقع (SLAM) بالخرائط الشبكية الاحتمالية
# Launch SLAM Toolbox Node in ROS 2
from launch import LaunchDescription
from launch_ros.actions import Node
def generate_launch_description():
    return LaunchDescription([
        Node(package='slam_toolbox', executable='async_slam_toolbox_node',
             name='slam_toolbox', output='screen')
  ])
