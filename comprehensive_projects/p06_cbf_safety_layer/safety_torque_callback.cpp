// Intelligent Robotics: From Fundamentals to AI Applications
// Program (P-6) — طبقة سلامة لذراع تشاركية بدوال حاجز التحكم (CBF)
void safety_torque_callback(const geometry_msgs::msg::Wrench::SharedPtr msg) {
    double contact_force = std::sqrt(msg->force.x*msg->force.x + msg->force.y*msg->force.y);
    if (contact_force > 15.0) { // 15 N threshold
        trigger_emergency_stop();
    }
}
