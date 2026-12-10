# البرنامج 9-1: تكميم الإجراءات الحركية في نماذج VLA
**Action tokenisation for VLA models**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل التاسع: نماذج الرؤية واللغة والعمل (VLA).

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`requirements.txt`](requirements.txt) — المكتبات المطلوبة
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل
- [`vla_action_tokenizer.py`](vla_action_tokenizer.py) — البرنامج كما ورد في الكتاب

## المتطلبات

- Python 3.10 أو أحدث
- `numpy`

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج**:
   ```bash
   cd ~/intelligent-robotics-book-code/chapter09_vla_models/program_9-1_vla_action_tokenizer
   ```
2. **تثبيت المكتبات المطلوبة**:
   ```bash
   pip install -r requirements.txt
   ```
3. **تشغيل البرنامج وعرض النتائج**:
   ```bash
   python3 vla_action_tokenizer.py
   ```

## المخرجات المتوقعة

```text
رميزات الإجراءات الحركية المكممة (Action Tokens): [148  79 213 128  95 178 249]
السرعات الحركية المعاد بناؤها (Reconstructed): [ 0.505 -1.194  2.106  0.012 -0.8    1.244  2.992]
```

---
[العودة إلى فهرس البرامج](../../README.md)
