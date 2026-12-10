# المشروع 4: روبوت توصيل بـ Nav2
**Nav2 delivery robot**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — المشاريع التطبيقية الشاملة.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`nav2_delivery.py`](nav2_delivery.py) — البرنامج كما ورد في الكتاب

## المتطلبات

- ROS 2 Humble + Nav2 + محاكي

> لم يُسجَّل لهذا البرنامج GIF لأن تشغيله يحتاج البيئة أعلاه (محاكي رسومي أو بطاقة RTX)، وهي غير متاحة في بيئة التسجيل.

## خطوات التنفيذ

1. **تشغيل Nav2 مع المحاكي** (الطرفية الأولى):
   ```bash
   source /opt/ros/humble/setup.bash
   ros2 launch nav2_bringup tb3_simulation_launch.py
   ```
2. **تشغيل برنامج التوصيل** (الطرفية الثانية):
   ```bash
   cd ~/intelligent-robotics-book-code/comprehensive_projects/project_04_nav2_delivery
   source /opt/ros/humble/setup.bash
   python3 nav2_delivery.py
   ```

---
[العودة إلى فهرس البرامج](../../README.md)
