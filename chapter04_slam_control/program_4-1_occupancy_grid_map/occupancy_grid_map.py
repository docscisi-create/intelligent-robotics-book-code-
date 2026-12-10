#!/usr/bin/env python3
# Intelligent Robotics: From Fundamentals to AI Applications
# Program (4-1) — إنشاء خريطة شبكية للإشغال (Occupancy Grid) من بيانات مستشعر الليدر ثنائي الأبعاد باستخدام Python
import numpy as np
import matplotlib.pyplot as plt

class OccupancyGridMap:
    def __init__(self, size_x=10.0, size_y=10.0, resolution=0.1):
        self.resolution = resolution
        self.width = int(size_x / resolution)
        self.height = int(size_y / resolution)
        # مصفوفة نسبة أرجحية السجلات (0 تعني احتمال 0.5)
        self.log_odds = np.zeros((self.width, self.height))

        # معلمات نموذج القياس المعكوس
        self.l_occ = 0.85   # نسبة أرجحية للخلية المشغولة
        self.l_free = -0.4  # نسبة أرجحية للخلية الفارغة

    def update_ray(self, robot_pose, angle, distance, max_range=8.0):
        if distance > max_range:
            return

        x0, y0 = robot_pose[0], robot_pose[1]
        x1 = x0 + distance * np.cos(angle + robot_pose[2])
        y1 = y0 + distance * np.sin(angle + robot_pose[2])

        # تحويل الإحداثيات إلى خلايا شبكية
        ix0, iy0 = int(x0 / self.resolution), int(y0 / self.resolution)
        ix1, iy1 = int(x1 / self.resolution), int(y1 / self.resolution)

        # خوارزمية بريسنهام لتتبع الشعاع (Bresenham's Ray Tracing)
        dx = abs(ix1 - ix0)
        dy = abs(iy1 - iy0)
        sx = 1 if ix0 < ix1 else -1
        sy = 1 if iy0 < iy1 else -1
        err = dx - dy

        x, y = ix0, iy0
        while True:
            if 0 <= x < self.width and 0 <= y < self.height:
                if x == ix1 and y == iy1:
                    # الخلية التي اصطدم بها الشعاع هي خلية مشغولة
                    self.log_odds[x, y] += self.l_occ
                    break
                else:
                    # الخلايا التي مر بها الشعاع هي خلايا فارغة
                    self.log_odds[x, y] += self.l_free

            if x == ix1 and y == iy1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy

    def get_probability_map(self):
        # تحويل log-odds إلى احتمالات
        return 1.0 - (1.0 / (1.0 + np.exp(self.log_odds)))

if __name__ == '__main__':
    grid = OccupancyGridMap(size_x=10.0, size_y=10.0, resolution=0.1)
    robot_pos = [5.0, 5.0, 0.0] # الروبوت في منتصف الخريطة

    # محاكاة مسح ليدر 360 درجة
    angles = np.linspace(0, 2 * np.pi, 360)
    distances = 3.0 + 0.5 * np.sin(angles * 4) # شكل محاكى لغرفة

    for angle, dist in zip(angles, distances):
        grid.update_ray(robot_pos, angle, dist)

    prob_map = grid.get_probability_map()
    print("تم بناء خريطة الإشغال الشبكية بنجاح. الأبعاد:", prob_map.shape)
