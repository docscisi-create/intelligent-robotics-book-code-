# الروبوتات الذكية: من الأساسيات إلى تطبيقات الذكاء الاصطناعي
# Intelligent Robotics: From Fundamentals to AI Applications — Book Code

برامج الكتاب مرتبة حسب الفصول وبنفس ترقيم الكتاب. لكل برنامج **مجلد خاص** فيه الكود وملف المتطلبات وصفحة شرح بخطوات التنفيذ، و**صورة متحركة (GIF) تعرض خطوات التشغيل الفعلي واحدة بعد الأخرى**.

**المؤلفون:** م.د. إسراء مهدي عبد الأمير، أ.د. نرجس مزعل شاتي، أ.م. ياسمين مكي محي الدين — كلية العلوم، الجامعة المستنصرية

## مثال: خطوات تشغيل برنامج ROS 2

![](chapter12_ros2_labs/program_12-2_cpp_publisher/run_steps.gif)

## البدء السريع

```bash
git clone https://github.com/docscisi-create/intelligent-robotics-book-code.git
cd intelligent-robotics-book-code
pip install -r requirements.txt        # numpy, matplotlib, pandas, filterpy
cd chapter03_planning/program_3-1_astar_planner
python3 astar_planner.py
```

برامج ROS 2 تحتاج ROS 2 Humble؛ خطوات كل برنامج مكتوبة في صفحته.

## تنظيم المستودع

```text
intelligent-robotics-book-code/
├── chapterNN_<topic>/
│   └── program_<رقم البرنامج>_<الاسم>/
│       ├── <الكود>.py            البرنامج كما في الكتاب
│       ├── requirements.txt      المكتبات المطلوبة
│       ├── run_steps.gif         خطوات التشغيل الفعلي
│       └── README.md             الشرح وخطوات التنفيذ والمخرجات
├── comprehensive_projects/       المشاريع التطبيقية الشاملة العشرة
├── tools/                        أدوات اختبار (بيانات ليدر ومفاصل وأودومتري) وأدوات التصوّر
└── docs/visualizations/          رسوم متحركة لنتائج بعض البرامج
```

## فهرس البرامج

الحالة: ✅ شُغّل وسُجّلت خطواته في GIF · ⚙️ يحتاج بيئة غير متاحة هنا (محاكي أو بطاقة RTX) · 🧩 مقتطف قصير من الكتاب


### الفصل الثاني: الإدراك الذكي ودمج المستشعرات

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| 2-1 | دمج قراءات المشفرات وIMU بمرشح كالمان | [`program_2-1_sensor_fusion_kalman`](chapter02_perception/program_2-1_sensor_fusion_kalman) | [✅ شُغّل فعلياً — GIF](chapter02_perception/program_2-1_sensor_fusion_kalman/run_steps.gif) |

### الفصل الثالث: خوارزميات التخطيط والملاحة

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| 3-1 | خوارزمية A* لإيجاد المسار على شبكة بعوائق | [`program_3-1_astar_planner`](chapter03_planning/program_3-1_astar_planner) | [✅ شُغّل فعلياً — GIF](chapter03_planning/program_3-1_astar_planner/run_steps.gif) |

### الفصل الرابع: التوطين والترسيم المتزامن والتحكم

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| 4-1 | بناء خريطة إشغال شبكية من بيانات الليدر | [`program_4-1_occupancy_grid_map`](chapter04_slam_control/program_4-1_occupancy_grid_map) | [✅ شُغّل فعلياً — GIF](chapter04_slam_control/program_4-1_occupancy_grid_map/run_steps.gif) |

### الفصل الخامس: الروبوتات التشاركية والسلامة

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| 5-1 | مراقب السلامة لروبوت تشاركي (ISO/TS 15066) | [`program_5-1_cobot_safety_monitor`](chapter05_cobots_safety/program_5-1_cobot_safety_monitor) | [✅ شُغّل فعلياً — GIF](chapter05_cobots_safety/program_5-1_cobot_safety_monitor/run_steps.gif) |

### الفصل السادس: التوائم الرقمية

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| 6-1 | جسر ROS 2 بين الروبوت الحقيقي وتوأمه الرقمي | [`program_6-1_digital_twin_bridge`](chapter06_digital_twins/program_6-1_digital_twin_bridge) | [✅ شُغّل فعلياً على ROS 2 — GIF](chapter06_digital_twins/program_6-1_digital_twin_bridge/run_steps.gif) |

### الفصل الثامن: الأخلاقيات والذكاء الاصطناعي القابل للتفسير

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| 8-1 | حوكمة قرارات الروبوت وشرحها (XAI) | [`program_8-1_trustworthy_governance`](chapter08_ethics_xai/program_8-1_trustworthy_governance) | [✅ شُغّل فعلياً — GIF](chapter08_ethics_xai/program_8-1_trustworthy_governance/run_steps.gif) |

### الفصل التاسع: نماذج الرؤية واللغة والعمل (VLA)

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| 9-1 | تكميم الإجراءات الحركية في نماذج VLA | [`program_9-1_vla_action_tokenizer`](chapter09_vla_models/program_9-1_vla_action_tokenizer) | [✅ شُغّل فعلياً — GIF](chapter09_vla_models/program_9-1_vla_action_tokenizer/run_steps.gif) |

### الفصل العاشر: واجهات الدماغ والحاسوب والحوسبة العصبية

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| 10-1 | خلية نبضية LIF ومولد أنماط CPG | [`program_10-1_lif_neuron_cpg`](chapter10_bci_neuromorphic/program_10-1_lif_neuron_cpg) | [✅ شُغّل فعلياً — GIF](chapter10_bci_neuromorphic/program_10-1_lif_neuron_cpg/run_steps.gif) |

### الفصل الحادي عشر: الروبوتات الدقيقة والنانوية

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| 11-1 | الدفع الحلزوني المغناطيسي وتماسك الأسراب | [`program_11-1_helical_propulsion_swarm`](chapter11_microrobotics/program_11-1_helical_propulsion_swarm) | [✅ شُغّل فعلياً — GIF](chapter11_microrobotics/program_11-1_helical_propulsion_swarm/run_steps.gif) |

### الفصل الثاني عشر: مختبرات ROS 2

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| 12-1 | عقدة ROS 2 بلغة Python | [`program_12-1_python_node`](chapter12_ros2_labs/program_12-1_python_node) | [✅ شُغّل فعلياً على ROS 2 — GIF](chapter12_ros2_labs/program_12-1_python_node/run_steps.gif) |
| 12-2 | ناشر سرعة بلغة C++ (حزمة colcon) | [`program_12-2_cpp_publisher`](chapter12_ros2_labs/program_12-2_cpp_publisher) | [✅ شُغّل فعلياً على ROS 2 — GIF](chapter12_ros2_labs/program_12-2_cpp_publisher/run_steps.gif) |
| 12-3 | خدمة فحص البطارية | [`program_12-3_battery_service`](chapter12_ros2_labs/program_12-3_battery_service) | [✅ شُغّل فعلياً على ROS 2 — GIF](chapter12_ros2_labs/program_12-3_battery_service/run_steps.gif) |
| 12-4 | معالجة بيانات الليدر | [`program_12-4_lidar_processor`](chapter12_ros2_labs/program_12-4_lidar_processor) | [✅ شُغّل فعلياً على ROS 2 — GIF](chapter12_ros2_labs/program_12-4_lidar_processor/run_steps.gif) |
| 12-5 | التنقل بـ Nav2 | [`program_12-5_nav2_commander`](chapter12_ros2_labs/program_12-5_nav2_commander) | ⚙️ يحتاج بيئة خاصة |
| 12-6 | شجرة سلوك Nav2 | [`program_12-6_behavior_tree`](chapter12_ros2_labs/program_12-6_behavior_tree) | ⚙️ يحتاج بيئة خاصة |
| 12-7 | جسر Isaac Sim مع ROS 2 | [`program_12-7_isaac_sim_bridge`](chapter12_ros2_labs/program_12-7_isaac_sim_bridge) | ⚙️ يحتاج بيئة خاصة |
| 12-8 | المشروع النهائي: عقدة الروبوت المستقل | [`program_12-8_grand_final_robot`](chapter12_ros2_labs/program_12-8_grand_final_robot) | [✅ شُغّل فعلياً على ROS 2 — GIF](chapter12_ros2_labs/program_12-8_grand_final_robot/run_steps.gif) |

### المشاريع التطبيقية الشاملة

| الرقم | الموضوع | المجلد | الحالة |
|---|---|---|---|
| م-1 | روبوت متنقل لتجنب العوائق | [`project_01_obstacle_avoidance`](comprehensive_projects/project_01_obstacle_avoidance) | [✅ شُغّل فعلياً — GIF](comprehensive_projects/project_01_obstacle_avoidance/run_steps.gif) |
| م-2 | تخطيط المسار العالمي بخوارزمية A* | [`project_02_astar_global_planner`](comprehensive_projects/project_02_astar_global_planner) | 🧩 مقتطف من الكتاب |
| م-3 | الترسيم الشبكي بـ SLAM Toolbox | [`project_03_slam_grid_mapping`](comprehensive_projects/project_03_slam_grid_mapping) | ⚙️ يحتاج بيئة خاصة |
| م-4 | روبوت توصيل بـ Nav2 | [`project_04_nav2_delivery`](comprehensive_projects/project_04_nav2_delivery) | ⚙️ يحتاج بيئة خاصة |
| م-5 | روبوت زراعي للكشف عن الآفات والرش الموضعي | [`project_05_agri_pest_spraying`](comprehensive_projects/project_05_agri_pest_spraying) | 🧩 مقتطف من الكتاب |
| م-6 | طبقة سلامة بدوال الحاجز (CBF) | [`project_06_cbf_safety_layer`](comprehensive_projects/project_06_cbf_safety_layer) | 🧩 مقتطف من الكتاب |
| م-7 | توأم رقمي في Isaac Sim | [`project_07_isaac_digital_twin`](comprehensive_projects/project_07_isaac_digital_twin) | ⚙️ يحتاج بيئة خاصة |
| م-8 | التحكم المشترك بواجهة الدماغ والحاسوب | [`project_08_bci_shared_autonomy`](comprehensive_projects/project_08_bci_shared_autonomy) | [✅ شُغّل فعلياً — GIF](comprehensive_projects/project_08_bci_shared_autonomy/run_steps.gif) |
| م-9 | تحويل الأوامر اللغوية إلى أفعال بنموذج VLA | [`project_09_vla_language_to_action`](comprehensive_projects/project_09_vla_language_to_action) | 🧩 مقتطف من الكتاب |
| م-10 | النظام المتكامل لروبوت متنقل مستقل | [`project_10_integrated_amr`](comprehensive_projects/project_10_integrated_amr) | ⚙️ يحتاج بيئة خاصة |

## ملاحظات

- كل صورة متحركة مسجلة من تشغيل حقيقي: برامج Python شُغّلت بـ Python 3.13، وبرامج ROS 2 على ROS 2 Humble فعلياً (rclpy وrclcpp وcolcon وأوامر `ros2`).
- حين لا يتوفر عتاد حقيقي (ليدر، ذراع روبوت) تأتي البيانات من أدوات الاختبار في `tools/`، ويُذكر ذلك أسفل الصورة.
- أُضيف إلى عقد ROS 2 إغلاق نظيف عند الضغط على Ctrl+C (`try/except/finally`) دون تغيير منطق البرامج.
- أُضيف ملف `demo_run.py` للمشروعين 1 و8 ليغذي الدالة الواردة في الكتاب ببيانات اختبار ويعرض نتائجها.
