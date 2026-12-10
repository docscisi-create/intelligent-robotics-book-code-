# البرنامج 12-5: التنقل بـ Nav2
**Navigation with Nav2**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الثاني عشر: مختبرات ROS 2.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`nav2_commander_script.py`](nav2_commander_script.py) — البرنامج كما ورد في الكتاب

## المتطلبات

- ROS 2 Humble + Nav2 + محاكي TurtleBot3 في Gazebo

> لم يُسجَّل لهذا البرنامج GIF لأن تشغيله يحتاج البيئة أعلاه (محاكي رسومي أو بطاقة RTX)، وهي غير متاحة في بيئة التسجيل.

## خطوات التنفيذ

1. **تشغيل محاكي TurtleBot3 مع Nav2** (الطرفية الأولى):
   ```bash
   source /opt/ros/humble/setup.bash
   export TURTLEBOT3_MODEL=burger
   ros2 launch nav2_bringup tb3_simulation_launch.py headless:=False
   ```
2. **تحديد الوضع الابتدائي للروبوت** من RViz باستعمال الزر `2D Pose Estimate`.
3. **تشغيل البرنامج** (الطرفية الثانية):
   ```bash
   cd ~/intelligent-robotics-book-code/chapter12_ros2_labs/program_12-5_nav2_commander
   source /opt/ros/humble/setup.bash
   python3 nav2_commander_script.py
   ```

---
[العودة إلى فهرس البرامج](../../README.md)
