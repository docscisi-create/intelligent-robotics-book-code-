# البرنامج 2-1: دمج قراءات المشفرات وIMU بمرشح كالمان
**Encoder + IMU fusion with a Kalman filter**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الثاني: الإدراك الذكي ودمج المستشعرات.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`requirements.txt`](requirements.txt) — المكتبات المطلوبة
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل
- [`sensor_fusion_kalman.py`](sensor_fusion_kalman.py) — البرنامج كما ورد في الكتاب

## المتطلبات

- Python 3.10 أو أحدث
- `numpy`
- `filterpy`

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج**:
   ```bash
   cd ~/intelligent-robotics-book-code/chapter02_perception/program_2-1_sensor_fusion_kalman
   ```
2. **تثبيت المكتبات المطلوبة**:
   ```bash
   pip install -r requirements.txt
   ```
3. **تشغيل البرنامج وعرض النتائج**:
   ```bash
   python3 sensor_fusion_kalman.py
   ```

## المخرجات المتوقعة

```text
الموضع المدمج المحدث: 0.1050 متر
السرعة المدمجة المحدثة: 1.0099 م/ث
```

---
[العودة إلى فهرس البرامج](../../README.md)
