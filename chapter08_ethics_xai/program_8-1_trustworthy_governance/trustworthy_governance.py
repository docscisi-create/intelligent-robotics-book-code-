# Intelligent Robotics: From Fundamentals to AI Applications
# Program (8-1) — مشروع مصغر: تصميم نظام حوكمة برمجي وشرح القرارات للروبوت (Mini-Project)
import numpy as np
import pandas as pd

class TrustworthyRobotGovernance:
    def __init__(self, fairness_threshold=0.80):
        self.threshold = fairness_threshold
        self.decision_log = []

    def evaluate_fairness(self, unprivileged_pass_rate, privileged_pass_rate):
        di = unprivileged_pass_rate / privileged_pass_rate if privileged_pass_rate > 0 else 0.0
        is_fair = di >= self.threshold
        return di, is_fair

    def generate_lime_explanation(self, sensor_inputs, weights):
        # Simplified local surrogate calculation
        contributions = {f'sensor_{i}': val * weights[i] for i, val in enumerate(sensor_inputs)}
        sorted_contrib = sorted(contributions.items(), key=lambda x: abs(x[1]), reverse=True)
        return sorted_contrib

# Execution test
gov = TrustworthyRobotGovernance()
di_score, status = gov.evaluate_fairness(0.65, 0.80)
explanation = gov.generate_lime_explanation([0.85, 1.20, 0.45], [0.4, -0.3, 0.8])
print(f'Disparate Impact: {di_score:.2f} | Compliant: {status}')
print(f'Top Explanation Features: {explanation[:2]}')
