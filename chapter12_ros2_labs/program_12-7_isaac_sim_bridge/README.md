# البرنامج 12-7: جسر Isaac Sim مع ROS 2
**Isaac Sim – ROS 2 bridge**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الثاني عشر: مختبرات ROS 2.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`isaac_sim_ros2_bridge.py`](isaac_sim_ros2_bridge.py) — البرنامج كما ورد في الكتاب

## المتطلبات

- NVIDIA Isaac Sim (بطاقة رسوميات RTX)

> لم يُسجَّل لهذا البرنامج GIF لأن تشغيله يحتاج البيئة أعلاه (محاكي رسومي أو بطاقة RTX)، وهي غير متاحة في بيئة التسجيل.

## خطوات التنفيذ

1. **تشغيل NVIDIA Isaac Sim** وتفعيل الإضافة `omni.isaac.ros2_bridge` من قائمة Window → Extensions.
2. **فتح نافذة Script Editor** من Window → Script Editor.
3. **لصق محتوى الملف `isaac_sim_ros2_bridge.py` وتشغيله**، ثم التحقق من الموضوعات من طرفية ROS 2:
   ```bash
   source /opt/ros/humble/setup.bash
   ros2 topic list
   ```

---
[العودة إلى فهرس البرامج](../../README.md)
