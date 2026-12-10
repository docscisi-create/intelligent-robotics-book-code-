# البرنامج 8-1: حوكمة قرارات الروبوت وشرحها (XAI)
**Trustworthy governance and explainability (XAI)**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الثامن: الأخلاقيات والذكاء الاصطناعي القابل للتفسير.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`requirements.txt`](requirements.txt) — المكتبات المطلوبة
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل
- [`trustworthy_governance.py`](trustworthy_governance.py) — البرنامج كما ورد في الكتاب

## المتطلبات

- Python 3.10 أو أحدث
- `numpy`
- `pandas`

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج**:
   ```bash
   cd ~/intelligent-robotics-book-code/chapter08_ethics_xai/program_8-1_trustworthy_governance
   ```
2. **تثبيت المكتبات المطلوبة**:
   ```bash
   pip install -r requirements.txt
   ```
3. **تشغيل البرنامج وعرض النتائج**:
   ```bash
   python3 trustworthy_governance.py
   ```

## المخرجات المتوقعة

```text
Disparate Impact: 0.81 | Compliant: True
Top Explanation Features: [('sensor_2', 0.36000000000000004), ('sensor_1', -0.36)]
```

---
[العودة إلى فهرس البرامج](../../README.md)
