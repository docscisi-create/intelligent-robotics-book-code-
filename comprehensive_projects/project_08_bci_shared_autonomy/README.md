# المشروع 8: التحكم المشترك بواجهة الدماغ والحاسوب
**BCI shared autonomy blending**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — المشاريع التطبيقية الشاملة.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`demo_run.py`](demo_run.py) — ملف تشغيل تجريبي أُضيف للمستودع يغذي البرنامج ببيانات اختبار
- [`requirements.txt`](requirements.txt) — المكتبات المطلوبة
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل
- [`shared_autonomy_blend.py`](shared_autonomy_blend.py) — البرنامج كما ورد في الكتاب

## المتطلبات

- Python 3.10 أو أحدث
- لا توجد مكتبات خارجية (مكتبة Python القياسية فقط)

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج**:
   ```bash
   cd ~/intelligent-robotics-book-code/comprehensive_projects/project_08_bci_shared_autonomy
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
alpha=1.0  u_bci=[0.35, 0.22]  u_auto=[0.4, 0.0]  ->  u=[0.35 m/s, 0.22 rad/s]
alpha=0.7  u_bci=[0.27, 0.32]  u_auto=[0.4, 0.0]  ->  u=[0.31 m/s, 0.23 rad/s]
alpha=0.5  u_bci=[0.23, 0.34]  u_auto=[0.4, 0.0]  ->  u=[0.31 m/s, 0.17 rad/s]
alpha=0.3  u_bci=[0.15, 0.34]  u_auto=[0.4, 0.0]  ->  u=[0.32 m/s, 0.10 rad/s]
alpha=0.0  u_bci=[0.21, 0.52]  u_auto=[0.4, 0.0]  ->  u=[0.40 m/s, 0.00 rad/s]
```

---
[العودة إلى فهرس البرامج](../../README.md)
