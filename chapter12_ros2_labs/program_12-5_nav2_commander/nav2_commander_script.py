# Intelligent Robotics: From Fundamentals to AI Applications
# Program (12-5) — المختبر الخامس: التنقل وتخطيط المسارات باستخدام Nav2 (Code Lab 5) (nav2_commander_script.py)
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy
from geometry_msgs.msg import PoseStamped
def main():
    rclpy.init()
    navigator = BasicNavigator()
    goal_pose = PoseStamped()
    goal_pose.header.frame_id = 'map'
    goal_pose.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose.pose.position.x = 3.5
    goal_pose.pose.position.y = 2.0
    goal_pose.pose.orientation.w = 1.0
    navigator.goToPose(goal_pose)
    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        if feedback:
            print(f'Distance remaining to target: {feedback.distance_remaining:.2f} m')
    result = navigator.getResult()
    if result == TaskResult.SUCCEEDED:
        print('Navigation Succeeded! Goal Reached.')
    else:
        print('Navigation Failed or Canceled.')
    rclpy.shutdown()
if __name__ == '__main__':
    main()
