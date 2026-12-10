# Intelligent Robotics: From Fundamentals to AI Applications
# Program (P-10) — المشروع التكاملي: روبوت متنقل مستقل متكامل
# Grand System Launch Orchestration
def generate_launch_description():
    return LaunchDescription([
        IncludeLaunchDescription('lidar_driver.launch.py'),
        IncludeLaunchDescription('slam_toolbox.launch.py'),
        IncludeLaunchDescription('nav2_bringup.launch.py'),
        Node(package='digital_twin_sync', executable='twin_publisher')
    ])
