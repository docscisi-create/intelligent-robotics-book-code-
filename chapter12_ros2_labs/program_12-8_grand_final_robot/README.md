# البرنامج 12-8: المشروع النهائي: عقدة الروبوت المستقل
**Grand final: autonomous robot node**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الثاني عشر: مختبرات ROS 2.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي على ROS 2 Humble، واختُصرت فيها فترات الانتظار الطويلة فقط. البيانات الحسية تأتي من أدوات الاختبار في مجلد [`tools/`](../../tools) لعدم وجود عتاد حقيقي.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`grand_final_autonomous_robot.py`](grand_final_autonomous_robot.py) — البرنامج كما ورد في الكتاب
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل

## المتطلبات

- ROS 2 Humble (على Ubuntu 22.04 أو عبر RoboStack)
- طرفيتان (Terminal 1 وTerminal 2)

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج** (في الطرفية الأولى):
   ```bash
   cd ~/intelligent-robotics-book-code/chapter12_ros2_labs/program_12-8_grand_final_robot
   ```
2. **تهيئة بيئة ROS 2 Humble** (في الطرفية الأولى):
   ```bash
   source /opt/ros/humble/setup.bash
   ```
3. **تشغيل عقدة الروبوت المستقل** (في الطرفية الأولى):
   ```bash
   python3 grand_final_autonomous_robot.py
   ```
4. **الانتقال إلى مجلد أدوات الاختبار** (في الطرفية الثانية):
   ```bash
   cd ~/intelligent-robotics-book-code/tools
   ```
5. **تهيئة بيئة ROS 2 في الطرفية الثانية**:
   ```bash
   source /opt/ros/humble/setup.bash
   ```
6. **نشر /scan و/odom ومتابعة أمر السرعة** (في الطرفية الثانية):
   ```bash
   python3 scan_sim.py & python3 odom_sim.py & sleep 0.8; ros2 topic echo /cmd_vel --field linear.x
   ```
7. **إيقاف العقد بالضغط على Ctrl+C** في الطرفيتين.

## المخرجات المتوقعة

الطرفية الأولى:

```text
[INFO] [1796923389.937583204] [autonomous_robot_master_node]: Grand Integrated Autonomous Robot Master Node INITIALIZED.
[WARN] [1796923401.570171011] [autonomous_robot_master_node]: Obstacle at 0.45m! Executing Spin Recovery.
[WARN] [1796923401.620427240] [autonomous_robot_master_node]: Obstacle at 0.45m! Executing Spin Recovery.
[WARN] [1796923401.670333444] [autonomous_robot_master_node]: Obstacle at 0.45m! Executing Spin Recovery.
[WARN] [1796923401.720547685] [autonomous_robot_master_node]: Obstacle at 0.45m! Executing Spin Recovery.
[WARN] [1796923401.770202328] [autonomous_robot_master_node]: Obstacle at 0.45m! Executing Spin Recovery.
...
```

الطرفية الثانية:

```text
0.4
---
0.4
---
0.4
---
0.4
---
0.4
---
0.4
---
...
```

---
[العودة إلى فهرس البرامج](../../README.md)
