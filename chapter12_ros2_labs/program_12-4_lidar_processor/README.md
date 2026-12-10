# البرنامج 12-4: معالجة بيانات الليدر
**LiDAR scan processing**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الثاني عشر: مختبرات ROS 2.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي على ROS 2 Humble، واختُصرت فيها فترات الانتظار الطويلة فقط. البيانات الحسية تأتي من أدوات الاختبار في مجلد [`tools/`](../../tools) لعدم وجود عتاد حقيقي.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`lidar_processor.py`](lidar_processor.py) — البرنامج كما ورد في الكتاب
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل

## المتطلبات

- ROS 2 Humble (على Ubuntu 22.04 أو عبر RoboStack)
- طرفيتان (Terminal 1 وTerminal 2)

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج** (في الطرفية الأولى):
   ```bash
   cd ~/intelligent-robotics-book-code/chapter12_ros2_labs/program_12-4_lidar_processor
   ```
2. **تهيئة بيئة ROS 2 Humble** (في الطرفية الأولى):
   ```bash
   source /opt/ros/humble/setup.bash
   ```
3. **تشغيل عقدة معالجة الليدر** (في الطرفية الأولى):
   ```bash
   python3 lidar_processor.py
   ```
4. **الانتقال إلى مجلد أدوات الاختبار** (في الطرفية الثانية):
   ```bash
   cd ~/intelligent-robotics-book-code/tools
   ```
5. **تهيئة بيئة ROS 2 في الطرفية الثانية**:
   ```bash
   source /opt/ros/humble/setup.bash
   ```
6. **نشر قراءات ليدر تجريبية على /scan** (في الطرفية الثانية):
   ```bash
   python3 scan_sim.py
   ```
7. **إيقاف العقد بالضغط على Ctrl+C** في الطرفيتين.

## المخرجات المتوقعة

الطرفية الأولى:

```text
[INFO] [1796923368.212516424] [lidar_processor_node]: LiDAR Processor Node Listening on /scan
[INFO] [1796923374.935143186] [lidar_processor_node]: Closest Obstacle Distance: 1.60 meters
[INFO] [1796923375.434825890] [lidar_processor_node]: Closest Obstacle Distance: 1.30 meters
[INFO] [1796923375.934505849] [lidar_processor_node]: Closest Obstacle Distance: 1.00 meters
[INFO] [1796923376.434392126] [lidar_processor_node]: Closest Obstacle Distance: 0.80 meters
[INFO] [1796923376.934614914] [lidar_processor_node]: Closest Obstacle Distance: 0.60 meters
...
```

الطرفية الثانية:

```text
```

---
[العودة إلى فهرس البرامج](../../README.md)
