# Intelligent Robotics: From Fundamentals to AI Applications
# Program (P-5) — روبوت زراعي للكشف عن الآفات والرش الموضعي
# Crop Disease Detection & Targeted Spray Trigger
def process_crop_frame(frame):
    boxes, labels = detect_pests_yolo(frame)
    for box, label in zip(boxes, labels):
        if label == 'pest':
            trigger_spray_actuator(box.center_x, box.center_y)
