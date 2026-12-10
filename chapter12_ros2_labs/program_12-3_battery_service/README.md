# البرنامج 12-3: خدمة فحص البطارية
**Battery-check service**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الثاني عشر: مختبرات ROS 2.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي على ROS 2 Humble، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`battery_service.py`](battery_service.py) — البرنامج كما ورد في الكتاب
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل

## المتطلبات

- ROS 2 Humble (على Ubuntu 22.04 أو عبر RoboStack)
- طرفيتان (Terminal 1 وTerminal 2)

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج** (في الطرفية الأولى):
   ```bash
   cd ~/intelligent-robotics-book-code/chapter12_ros2_labs/program_12-3_battery_service
   ```
2. **تهيئة بيئة ROS 2 Humble** (في الطرفية الأولى):
   ```bash
   source /opt/ros/humble/setup.bash
   ```
3. **تشغيل خادم الخدمة** (في الطرفية الأولى):
   ```bash
   python3 battery_service.py
   ```
4. **تهيئة بيئة ROS 2 في الطرفية الثانية**:
   ```bash
   source /opt/ros/humble/setup.bash
   ```
5. **استدعاء خدمة فحص البطارية** (في الطرفية الثانية):
   ```bash
   ros2 service call /check_battery std_srvs/srv/Trigger
   ```
6. **إيقاف العقدة بالضغط على Ctrl+C** في الطرفية الأولى.

## المخرجات المتوقعة

الطرفية الأولى:

```text
[INFO] [1796923351.363616895] [battery_service_node]: Battery Check Service is READY on /check_battery
[INFO] [1796923357.568162290] [battery_service_node]: Served battery health status query.
```

الطرفية الثانية:

```text
waiting for service to become available...
requester: making request: std_srvs.srv.Trigger_Request()

response:
std_srvs.srv.Trigger_Response(success=True, message='Battery Voltage: 24.8V (88% Capacity)')

```

---
[العودة إلى فهرس البرامج](../../README.md)
