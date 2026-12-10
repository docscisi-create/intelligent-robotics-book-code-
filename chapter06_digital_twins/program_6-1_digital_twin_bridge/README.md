# البرنامج 6-1: جسر ROS 2 بين الروبوت الحقيقي وتوأمه الرقمي
**ROS 2 bridge between a robot and its digital twin**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل السادس: التوائم الرقمية.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي على ROS 2 Humble، واختُصرت فيها فترات الانتظار الطويلة فقط. البيانات الحسية تأتي من أدوات الاختبار في مجلد [`tools/`](../../tools) لعدم وجود عتاد حقيقي.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`digital_twin_bridge.py`](digital_twin_bridge.py) — البرنامج كما ورد في الكتاب
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل

## المتطلبات

- ROS 2 Humble (على Ubuntu 22.04 أو عبر RoboStack)
- طرفيتان (Terminal 1 وTerminal 2)

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج** (في الطرفية الأولى):
   ```bash
   cd ~/intelligent-robotics-book-code/chapter06_digital_twins/program_6-1_digital_twin_bridge
   ```
2. **تهيئة بيئة ROS 2 Humble** (في الطرفية الأولى):
   ```bash
   source /opt/ros/humble/setup.bash
   ```
3. **تشغيل جسر التوأم الرقمي** (في الطرفية الأولى):
   ```bash
   python3 digital_twin_bridge.py
   ```
4. **الانتقال إلى مجلد أدوات الاختبار** (في الطرفية الثانية):
   ```bash
   cd ~/intelligent-robotics-book-code/tools
   ```
5. **تهيئة بيئة ROS 2 في الطرفية الثانية**:
   ```bash
   source /opt/ros/humble/setup.bash
   ```
6. **نشر حالة المفاصل ومتابعة أوامر التوأم** (في الطرفية الثانية):
   ```bash
   python3 joint_state_sim.py & sleep 0.5; ros2 topic echo /virtual_twin/joint_commands --field position
   ```
7. **إيقاف العقد بالضغط على Ctrl+C** في الطرفيتين.

## المخرجات المتوقعة

الطرفية الأولى:

```text
[INFO] [1796923273.930954037] [digital_twin_bridge]: Digital Twin ROS 2 Bridge is ACTIVE.
```

الطرفية الثانية:

```text
array('d', [0.241, 0.264, 0.101])
---
array('d', [0.422, 0.163, 0.101])
---
array('d', [0.5, 0.022000000000000002, 0.101])
---
array('d', [0.456, -0.124, 0.101])
---
array('d', [0.3, -0.239, 0.101])
---
array('d', [0.072, -0.296, 0.101])
---
...
```

---
[العودة إلى فهرس البرامج](../../README.md)
