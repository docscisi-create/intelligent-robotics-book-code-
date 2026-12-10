# المشروع 10: النظام المتكامل لروبوت متنقل مستقل
**Integrated autonomous mobile robot**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — المشاريع التطبيقية الشاملة.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`integrated_system.launch.py`](integrated_system.launch.py) — البرنامج كما ورد في الكتاب

## المتطلبات

- ROS 2 Humble + Nav2 + slam_toolbox + محاكي

> لم يُسجَّل لهذا البرنامج GIF لأن تشغيله يحتاج البيئة أعلاه (محاكي رسومي أو بطاقة RTX)، وهي غير متاحة في بيئة التسجيل.

## خطوات التنفيذ

1. **تثبيت الحزم المطلوبة**:
   ```bash
   sudo apt install ros-humble-slam-toolbox ros-humble-navigation2 ros-humble-nav2-bringup
   ```
2. **تشغيل المحاكي أو الروبوت الحقيقي** الذي ينشر `/scan` و`/odom` و`/tf`.
3. **تشغيل ملف الإطلاق**:
   ```bash
   cd ~/intelligent-robotics-book-code/comprehensive_projects/project_10_integrated_amr
   source /opt/ros/humble/setup.bash
   ros2 launch ./integrated_system.launch.py
   ```

---
[العودة إلى فهرس البرامج](../../README.md)
