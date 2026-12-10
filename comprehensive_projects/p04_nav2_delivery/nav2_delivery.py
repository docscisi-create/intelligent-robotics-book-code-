# Intelligent Robotics: From Fundamentals to AI Applications
# Program (P-4) — منصة لتوصيل الطرود داخل المباني باستخدام Nav2
from nav2_simple_commander.robot_navigator import BasicNavigator, PoseStamped
navigator = BasicNavigator()
goal_pose = PoseStamped()
goal_pose.pose.position.x = 5.0
goal_pose.pose.position.y = 2.5
navigator.goToPose(goal_pose)
