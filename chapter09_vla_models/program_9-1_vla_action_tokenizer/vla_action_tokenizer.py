# Intelligent Robotics: From Fundamentals to AI Applications
# Program (9-1) — مشروع مصغر: تنفيذ محاكاة بنية VLA وتوليد الإجراءات الحركية (Mini-Project)
import numpy as np

class VLAActionTokenizer:
    def __init__(self, num_bins=256, action_min=-3.14, action_max=3.14):
        self.num_bins = num_bins
        self.action_min = action_min
        self.action_max = action_max

    def encode_action(self, continuous_action):
        # المعادلة (2.9): تحويل الحركة المستمرة إلى رميزات منقطعة
        norm_action = (continuous_action - self.action_min) / (self.action_max - self.action_min)
        norm_action = np.clip(norm_action, 0.0, 1.0)
        token_id = np.round(norm_action * (self.num_bins - 1)).astype(int)
        return token_id

    def decode_token(self, token_id):
        # إعادة فك الرميزات إلى سرعة فيزيائية مستمرة
        norm_action = token_id / (self.num_bins - 1)
        continuous_action = norm_action * (self.action_max - self.action_min) + self.action_min
        return continuous_action

# محاكاة تحكم مفصل ذراع روبوت 7-DOF
tokenizer = VLAActionTokenizer(num_bins=256, action_min=-3.14, action_max=3.14)
joint_velocities = np.array([0.5, -1.2, 2.1, 0.0, -0.8, 1.25, 3.0])

# 1. التكميم إلى رميزات VLA
tokens = tokenizer.encode_action(joint_velocities)
print(f"رميزات الإجراءات الحركية المكممة (Action Tokens): {tokens}")

# 2. فك الرميزات إلى سرعات فيزيائية
reconstructed_vels = tokenizer.decode_token(tokens)
print(f"السرعات الحركية المعاد بناؤها (Reconstructed): {np.round(reconstructed_vels, 3)}")
