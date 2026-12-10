# البرنامج 12-6: شجرة سلوك Nav2
**Nav2 behaviour tree**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الثاني عشر: مختبرات ROS 2.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`nav2_behavior_tree.xml`](nav2_behavior_tree.xml) — البرنامج كما ورد في الكتاب

## المتطلبات

- ROS 2 Humble + Nav2 (BT Navigator)

> لم يُسجَّل لهذا البرنامج GIF لأن تشغيله يحتاج البيئة أعلاه (محاكي رسومي أو بطاقة RTX)، وهي غير متاحة في بيئة التسجيل.

## خطوات التنفيذ

1. **نسخ ملف الشجرة** إلى حزمة الإعدادات الخاصة بك أو أي مسار معروف.
2. **ضبط مسار الشجرة** في ملف إعدادات Nav2 (`nav2_params.yaml`):
   ```yaml
   bt_navigator:
     ros__parameters:
       default_nav_to_pose_bt_xml: "~/intelligent-robotics-book-code/chapter12_ros2_labs/program_12-6_behavior_tree/nav2_behavior_tree.xml"
   ```
3. **تشغيل Nav2** بملف الإعدادات المعدّل:
   ```bash
   source /opt/ros/humble/setup.bash
   ros2 launch nav2_bringup navigation_launch.py params_file:=nav2_params.yaml
   ```

---
[العودة إلى فهرس البرامج](../../README.md)
