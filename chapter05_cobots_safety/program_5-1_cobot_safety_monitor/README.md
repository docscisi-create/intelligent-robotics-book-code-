# البرنامج 5-1: مراقب السلامة لروبوت تشاركي (ISO/TS 15066)
**Collaborative-robot safety monitor (ISO/TS 15066)**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الخامس: الروبوتات التشاركية والسلامة.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`cobot_safety_monitor.py`](cobot_safety_monitor.py) — البرنامج كما ورد في الكتاب
- [`requirements.txt`](requirements.txt) — المكتبات المطلوبة
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل

## المتطلبات

- Python 3.10 أو أحدث
- لا توجد مكتبات خارجية (مكتبة Python القياسية فقط)

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج**:
   ```bash
   cd ~/intelligent-robotics-book-code/chapter05_cobots_safety/program_5-1_cobot_safety_monitor
   ```
2. **عرض ملف المتطلبات (لا توجد مكتبات خارجية)**:
   ```bash
   cat requirements.txt
   ```
3. **تشغيل البرنامج وعرض النتائج**:
   ```bash
   python3 cobot_safety_monitor.py
   ```
4. **توليد الرسم المتحرك للنتائج**:
   ```bash
   python3 ../../tools/visualize/viz_cobot_safety.py
   ```

## المخرجات المتوقعة

```text
Status: EMERGENCY_STOP, Safe Velocity Command: 0.00 m/s
```

## تصوّر النتائج

![تصوّر](../../docs/visualizations/viz_5_1_cobot_safety.gif)

يُولَّد هذا الرسم المتحرك بالخطوة الأخيرة أعلاه من نتائج البرنامج نفسه.

---
[العودة إلى فهرس البرامج](../../README.md)
