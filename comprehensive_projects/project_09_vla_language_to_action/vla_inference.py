# Intelligent Robotics: From Fundamentals to AI Applications
# Program (P-9) — تحويل الأوامر اللغوية إلى أفعال حركية بنموذج VLA
# VLA Action Inference
text_prompt = "Pick up the green apple and place it on the tray"
action_tokens = vla_model.generate(image_input, text_prompt)
joint_angles = action_tokenizer.decode(action_tokens)
robot_arm.execute_trajectory(joint_angles)
