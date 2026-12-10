# Intelligent Robotics: From Fundamentals to AI Applications
# Program (P-7) — توأم رقمي لروبوت متنقل عبر Isaac Sim وROS 2
# Isaac Sim Omnigraph ROS 2 Joint State Publisher
import omni.graph.core as og
og.Controller.edit("/World/ActionGraph", {
    og.Controller.Keys.CREATE_NODES: [("PubJoints", "omni.isaac.ros2_bridge.ROS2PublishJointState")]
})
