# البرنامج 10-1: خلية نبضية LIF ومولد أنماط CPG
**LIF spiking neuron and CPG**

من كتاب «الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي» — الفصل العاشر: واجهات الدماغ والحاسوب والحوسبة العصبية.

## التشغيل خطوة بخطوة

![خطوات التشغيل](run_steps.gif)

> الصورة المتحركة مسجّلة من تشغيل حقيقي، واختُصرت فيها فترات الانتظار الطويلة فقط.

## الملفات

- [`README.md`](README.md) — هذا الملف
- [`lif_neuron_cpg.py`](lif_neuron_cpg.py) — البرنامج كما ورد في الكتاب
- [`requirements.txt`](requirements.txt) — المكتبات المطلوبة
- [`run_steps.gif`](run_steps.gif) — خطوات التشغيل

## المتطلبات

- Python 3.10 أو أحدث
- `numpy`

## خطوات التنفيذ

1. **الانتقال إلى مجلد البرنامج**:
   ```bash
   cd ~/intelligent-robotics-book-code/chapter10_bci_neuromorphic/program_10-1_lif_neuron_cpg
   ```
2. **تثبيت المكتبات المطلوبة**:
   ```bash
   pip install -r requirements.txt
   ```
3. **تشغيل البرنامج وعرض النتائج**:
   ```bash
   python3 lif_neuron_cpg.py
   ```
4. **توليد الرسم المتحرك للنتائج**:
   ```bash
   python3 ../../tools/visualize/viz_lif_cpg.py
   ```

## المخرجات المتوقعة

```text
LIF Simulation Complete: Total Spikes Generated = 2
First Spike Fired at t = 37.74 ms
CPG Generator Ready: Left & Right Leg Phase Correlation = -1.0 (Balanced Walk)
```

## تصوّر النتائج

![تصوّر](../../docs/visualizations/viz_10_1_lif_cpg.gif)

يُولَّد هذا الرسم المتحرك بالخطوة الأخيرة أعلاه من نتائج البرنامج نفسه.

---
[العودة إلى فهرس البرامج](../../README.md)
