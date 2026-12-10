# البرنامج 11-1: الدفع الحلزوني المغناطيسي وتماسك الأسراب
**Helical magnetic propulsion and swarm cohesion**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل الحادي عشر: الروبوتات الدقيقة والنانوية.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`helical_propulsion_swarm.py`](helical_propulsion_swarm.py) — البرنامج كما ورد في الكتاب
- [`requirements.txt`](requirements.txt) — المكتبات المطلوبة
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل

## المتطلبات

- Python 3.10 أو أحدث
- `numpy`

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج**:
   ```bash
   cd ~/intelligent-robotics-book-code/chapter11_microrobotics/program_11-1_helical_propulsion_swarm
   ```
2. **تثبيت المكتبات المطلوبة**:
   ```bash
   pip install -r requirements.txt
   ```
3. **تشغيل البرنامج وعرض النتائج**:
   ```bash
   python3 helical_propulsion_swarm.py
   ```
4. **توليد الرسم المتحرك للنتائج**:
   ```bash
   python3 ../../tools/visualize/viz_helical_swarm.py
   ```

## المخرجات المتوقعة

```text
Calculated Helical Velocity: 46.96 um/s
Total Targeted Drug Flux (J): 1.1739e-04 mol/m^2.s
Swarm Interaction Simulation Complete.Stable Equilibrium Reached.
```

## تصوّر النتائج

![تصوّر](../../docs/visualizations/viz_11_1_helical_swarm.gif)

يُولَّد هذا الرسم المتحرك بالخطوة الأخيرة أعلاه من نتائج البرنامج نفسه.

---
[العودة إلى فهرس البرامج](../../README.md)
