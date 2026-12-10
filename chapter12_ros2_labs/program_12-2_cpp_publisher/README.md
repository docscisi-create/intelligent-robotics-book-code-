# البرنامج 12-2: ناشر سرعة بلغة C++ (حزمة colcon)
**C++ velocity publisher (colcon package)**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الثاني عشر: مختبرات ROS 2.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي على ROS 2 Humble، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل
- [`velocity_publisher_cpp`](velocity_publisher_cpp) — البرنامج كما ورد في الكتاب

## المتطلبات

- ROS 2 Humble (على Ubuntu 22.04 أو عبر RoboStack)
- طرفيتان (Terminal 1 وTerminal 2)

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج** (في الطرفية الأولى):
   ```bash
   cd ~/intelligent-robotics-book-code/chapter12_ros2_labs/program_12-2_cpp_publisher
   ```
2. **نسخ الحزمة إلى مساحة عمل ROS 2** (في الطرفية الأولى):
   ```bash
   mkdir -p ~/ros2_ws/src && cp -r velocity_publisher_cpp ~/ros2_ws/src/
   ```
3. **الانتقال إلى مساحة العمل** (في الطرفية الأولى):
   ```bash
   cd ~/ros2_ws
   ```
4. **تهيئة بيئة ROS 2 Humble** (في الطرفية الأولى):
   ```bash
   source /opt/ros/humble/setup.bash
   ```
5. **بناء الحزمة بأداة colcon** (في الطرفية الأولى):
   ```bash
   colcon build --packages-select velocity_publisher_cpp
   ```
6. **تحميل الحزمة المبنية** (في الطرفية الأولى):
   ```bash
   source install/setup.bash
   ```
7. **تشغيل عقدة الناشر** (في الطرفية الأولى):
   ```bash
   ros2 run velocity_publisher_cpp velocity_publisher
   ```
8. **تهيئة بيئة ROS 2 في الطرفية الثانية**:
   ```bash
   source /opt/ros/humble/setup.bash
   ```
9. **متابعة رسائل السرعة على /cmd_vel** (في الطرفية الثانية):
   ```bash
   ros2 topic echo /cmd_vel
   ```
10. **إيقاف العقد بالضغط على Ctrl+C** في الطرفيتين.

## المخرجات المتوقعة

الطرفية الأولى:

```text
[INFO] [1796923333.235246553] [velocity_publisher_node]: C++ Velocity Publisher Node initialized.
[INFO] [1796923333.735410405] [velocity_publisher_node]: Published cmd_vel: Linear X=0.50, Angular Z=0.20
[INFO] [1796923334.235403542] [velocity_publisher_node]: Published cmd_vel: Linear X=0.50, Angular Z=0.20
[INFO] [1796923334.735448987] [velocity_publisher_node]: Published cmd_vel: Linear X=0.50, Angular Z=0.20
[INFO] [1796923335.235415799] [velocity_publisher_node]: Published cmd_vel: Linear X=0.50, Angular Z=0.20
[INFO] [1796923335.735450800] [velocity_publisher_node]: Published cmd_vel: Linear X=0.50, Angular Z=0.20
...
```

الطرفية الثانية:

```text
linear:
  x: 0.5
  y: 0.0
  z: 0.0
angular:
  x: 0.0
  y: 0.0
  z: 0.2
---
linear:
  x: 0.5
  y: 0.0
...
```

---
[العودة إلى فهرس البرامج](../../README.md)
