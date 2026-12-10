# المشروع 7: توأم رقمي في Isaac Sim
**Isaac Sim digital twin**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — المشاريع التطبيقية الشاملة.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`isaac_joint_state_graph.py`](isaac_joint_state_graph.py) — البرنامج كما ورد في الكتاب

## المتطلبات

- NVIDIA Isaac Sim (بطاقة رسوميات RTX)

> لم يُسجَّل لهذا البرنامج GIF لأن تشغيله يحتاج البيئة أعلاه (محاكي رسومي أو بطاقة RTX)، وهي غير متاحة في بيئة التسجيل.

## خطوات التنفيذ

1. **تشغيل NVIDIA Isaac Sim** وتفعيل الإضافة `omni.isaac.ros2_bridge` من قائمة Window → Extensions.
2. **فتح نافذة Script Editor** من Window → Script Editor.
3. **لصق محتوى الملف `isaac_joint_state_graph.py` وتشغيله**، ثم التحقق من الموضوعات من طرفية ROS 2:
   ```bash
   source /opt/ros/humble/setup.bash
   ros2 topic list
   ```

---
[العودة إلى فهرس البرامج](../../README.md)
