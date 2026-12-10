# المشروع 1: روبوت متنقل لتجنب العوائق
**Mobile robot obstacle avoidance**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — المشاريع التطبيقية الشاملة.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`demo_run.py`](demo_run.py) — ملف تشغيل تجريبي أُضيف للمستودع يغذي البرنامج ببيانات اختبار
- [`obstacle_avoidance.py`](obstacle_avoidance.py) — البرنامج كما ورد في الكتاب
- [`requirements.txt`](requirements.txt) — المكتبات المطلوبة
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل

## المتطلبات

- Python 3.10 أو أحدث
- لا توجد مكتبات خارجية (مكتبة Python القياسية فقط)

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج**:
   ```bash
   cd ~/intelligent-robotics-book-code/comprehensive_projects/project_01_obstacle_avoidance
   ```
2. **عرض ملف المتطلبات (لا توجد مكتبات خارجية)**:
   ```bash
   cat requirements.txt
   ```
3. **تشغيل البرنامج وعرض النتائج**:
   ```bash
   python3 demo_run.py
   ```

## المخرجات المتوقعة

```text
t=0.00s  min_range=2.00 m  ->  v=0.3 m/s, w=0.0 rad/s
t=0.25s  min_range=1.80 m  ->  v=0.3 m/s, w=0.0 rad/s
t=0.50s  min_range=1.60 m  ->  v=0.3 m/s, w=0.0 rad/s
t=0.75s  min_range=1.40 m  ->  v=0.3 m/s, w=0.0 rad/s
t=1.00s  min_range=1.20 m  ->  v=0.3 m/s, w=0.0 rad/s
t=1.25s  min_range=1.00 m  ->  v=0.3 m/s, w=0.0 rad/s
t=1.50s  min_range=0.80 m  ->  v=0.3 m/s, w=0.0 rad/s
t=1.75s  min_range=0.60 m  ->  v=0.3 m/s, w=0.0 rad/s
t=2.00s  min_range=0.40 m  ->  v=0.0 m/s, w=0.5 rad/s
t=2.25s  min_range=1.60 m  ->  v=0.3 m/s, w=0.0 rad/s
t=2.50s  min_range=1.60 m  ->  v=0.3 m/s, w=0.0 rad/s
t=2.75s  min_range=1.60 m  ->  v=0.3 m/s, w=0.0 rad/s
```

---
[العودة إلى فهرس البرامج](../../README.md)
