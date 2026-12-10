#!/usr/bin/env python3
# Intelligent Robotics: From Fundamentals to AI Applications
# Program (2-1) — دمج قراءات مستشعر السرعة الخطية من المشفرات ومرشح IMU باستخدام مكتبة filterpy بلغة Python
import numpy as np
from filterpy.kalman import KalmanFilter

def run_sensor_fusion_lab():
    # إنشاء مرشح كالمان أحادي البعد لتقدير الموضع والسرعة
    kf = KalmanFilter(dim_x=2, dim_z=2)

    # حالة الابتدائي: [الموضع, السرعة]
    kf.x = np.array([[0.0], [0.0]])

    # مصفوفة الانتقال الزمني dt = 0.1 ثانية
    dt = 0.1
    kf.F = np.array([[1.0, dt],
                     [0.0, 1.0]])

    # مصفوفة الملاحظات (نستقبل الموضع من الليدر والسرعة من المشفر)
    kf.H = np.array([[1.0, 0.0],
                     [0.0, 1.0]])

    # مصفوفات التباين والضوضاء
    kf.P *= 10.0  # عدم يقين ابتدائي
    kf.R = np.array([[0.05, 0.0],   # ضوضاء الليدر
                     [0.0,  0.1]])  # ضوضاء المشفر
    kf.Q = np.array([[0.01, 0.0],
                     [0.0,  0.01]]) # ضوضاء النظام

    # محاكاة خطوة تنبؤ وتحديث
    sensor_measurement = np.array([[0.105], [1.02]]) # [موضع_ليدر, سرعة_مشفر]

    kf.predict()
    kf.update(sensor_measurement)

    print(f"الموضع المدمج المحدث: {kf.x[0,0]:.4f} متر")
    print(f"السرعة المدمجة المحدثة: {kf.x[1,0]:.4f} م/ث")

if __name__ == '__main__':
    run_sensor_fusion_lab()
