# Intelligent Robotics: From Fundamentals to AI Applications
# Program (12-7) — المختبر السابع: تكامل ROS 2 مع محاكي Isaac Sim (Code Lab 7) (isaac_sim_ros2_bridge.py)
import omni
from omni.isaac.core import SimulationContext
from omni.isaac.core.utils.extensions import enable_extension

enable_extension("omni.isaac.ros2_bridge")

simulation_context = SimulationContext(stage_units_in_meters=1.0)
simulation_context.initialize_physics()
simulation_context.play()

print("NVIDIA Isaac Sim ROS 2 Bridge Enabled. Publishing /clock and /tf_static")
