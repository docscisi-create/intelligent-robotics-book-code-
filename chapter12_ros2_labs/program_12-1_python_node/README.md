# البرنامج 12-1: عقدة ROS 2 بلغة Python
**ROS 2 Python node**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الثاني عشر: مختبرات ROS 2.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي على ROS 2 Humble، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل
- [`sensor_monitor_node.py`](sensor_monitor_node.py) — البرنامج كما ورد في الكتاب

## المتطلبات

- ROS 2 Humble (على Ubuntu 22.04 أو عبر RoboStack)
- طرفيتان (Terminal 1 وTerminal 2)

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج** (في الطرفية الأولى):
   ```bash
   cd ~/intelligent-robotics-book-code/chapter12_ros2_labs/program_12-1_python_node
   ```
2. **تهيئة بيئة ROS 2 Humble** (في الطرفية الأولى):
   ```bash
   source /opt/ros/humble/setup.bash
   ```
3. **تشغيل العقدة في الطرفية الأولى**:
   ```bash
   python3 sensor_monitor_node.py
   ```
4. **تهيئة بيئة ROS 2 في الطرفية الثانية**:
   ```bash
   source /opt/ros/humble/setup.bash
   ```
5. **عرض العقد العاملة** (في الطرفية الثانية):
   ```bash
   ros2 node list
   ```
6. **عرض منشورات العقدة وخدماتها** (في الطرفية الثانية):
   ```bash
   ros2 node info /sensor_monitor_node
   ```
7. **إيقاف العقدة بالضغط على Ctrl+C** في الطرفية الأولى.

## المخرجات المتوقعة

الطرفية الأولى:

```text
[INFO] [1796923297.211174793] [sensor_monitor_node]: Sensor Monitor Node initialized.
[INFO] [1796923298.202541425] [sensor_monitor_node]: Reading sensor metrics... Status: All systems NOMINAL.
[INFO] [1796923299.202430750] [sensor_monitor_node]: Reading sensor metrics... Status: All systems NOMINAL.
[INFO] [1796923300.202254517] [sensor_monitor_node]: Reading sensor metrics... Status: All systems NOMINAL.
[INFO] [1796923301.202435314] [sensor_monitor_node]: Reading sensor metrics... Status: All systems NOMINAL.
[INFO] [1796923302.202388628] [sensor_monitor_node]: Reading sensor metrics... Status: All systems NOMINAL.
...
```

الطرفية الثانية:

```text
/sensor_monitor_node
  Subscribers:

  Publishers:
    /parameter_events: rcl_interfaces/msg/ParameterEvent
    /rosout: rcl_interfaces/msg/Log
  Service Servers:
    /sensor_monitor_node/describe_parameters: rcl_interfaces/srv/DescribeParameters
    /sensor_monitor_node/get_parameter_types: rcl_interfaces/srv/GetParameterTypes
    /sensor_monitor_node/get_parameters: rcl_interfaces/srv/GetParameters
    /sensor_monitor_node/list_parameters: rcl_interfaces/srv/ListParameters
    /sensor_monitor_node/set_parameters: rcl_interfaces/srv/SetParameters
...
```

---
[العودة إلى فهرس البرامج](../../README.md)
