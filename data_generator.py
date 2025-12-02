"""
    独立负责数据清洗和生成
"""

import random
from faker import Faker
from database import db_manager
from config import DEPARTMENTS, DIAGNOSES, GENERATE_COUNT

fake = Faker('zh_CN')

def run_data_generation():
    """生成模拟医疗数据"""
    print("-" * 30)
    print("开始初始化数据...")

    # 1. 清理旧数据
    db_manager.patients.delete_many({})
    db_manager.appointments.delete_many({})
    print("[INFO] 旧数据已清空")

    patient_list = []
    appointment_list = []

    print(f"[INFO] 正在生成 {GENERATE_COUNT} 名患者及其诊疗记录...")

    for _ in range(GENERATE_COUNT):
        # 生成患者
        p_id = fake.uuid4()
        patient = {
            "_id": p_id,
            "name": fake.name(),
            "age": random.randint(1, 95),
            "gender": random.choice(['男', '女']),
            "address": fake.address(),
            "phone": fake.phone_number(),
            "created_at": fake.date_time_this_decade()
        }
        patient_list.append(patient)

        # 生成该患者的 0-5 条预约记录
        for _ in range(random.randint(0, 5)):
            appt = {
                "patient_id": p_id,
                "doctor_name": fake.last_name() + "主任",
                "department": random.choice(DEPARTMENTS),
                "diagnosis": random.choice(DIAGNOSES),
                "fee": round(random.uniform(30.0, 800.0), 2),
                "date": fake.date_time_this_year(),
                "status": random.choice(['已完成', '待就诊', '已取消'])
            }
            appointment_list.append(appt)

    # 批量插入
    if patient_list:
        db_manager.patients.insert_many(patient_list)
    if appointment_list:
        db_manager.appointments.insert_many(appointment_list)

    print(f"[SUCCESS] 数据生成完毕！")
    print(f"   - 患者数: {len(patient_list)}")
    print(f"   - 诊疗记录数: {len(appointment_list)}")