# البرنامج 4-1: بناء خريطة إشغال شبكية من بيانات الليدر
**Occupancy grid mapping from LiDAR data**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الرابع: التوطين والترسيم المتزامن والتحكم.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`occupancy_grid_map.py`](occupancy_grid_map.py) — البرنامج كما ورد في الكتاب
- [`requirements.txt`](requirements.txt) — المكتبات المطلوبة
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل

## المتطلبات

- Python 3.10 أو أحدث
- `numpy`
- `matplotlib`

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج**:
   ```bash
   cd ~/intelligent-robotics-book-code/chapter04_slam_control/program_4-1_occupancy_grid_map
   ```
2. **تثبيت المكتبات المطلوبة**:
   ```bash
   pip install -r requirements.txt
   ```
3. **تشغيل البرنامج وعرض النتائج**:
   ```bash
   python3 occupancy_grid_map.py
   ```
4. **توليد الرسم المتحرك للنتائج**:
   ```bash
   python3 ../../tools/visualize/viz_occupancy_grid.py
   ```

## المخرجات المتوقعة

```text
تم بناء خريطة الإشغال الشبكية بنجاح. الأبعاد: (100, 100)
```

## تصوّر النتائج

![تصوّر](../../docs/visualizations/viz_4_1_occupancy_grid.gif)

يُولَّد هذا الرسم المتحرك بالخطوة الأخيرة أعلاه من نتائج البرنامج نفسه.

---
[العودة إلى فهرس البرامج](../../README.md)
