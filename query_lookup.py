"""
    多表查询：患者全视图查询
"""

import random
from database import db_manager


def query_patient_full_history():
    """使用 $lookup 关联查询：根据用户输入的姓名查询患者信息 + 诊疗记录"""
    print("-" * 30)
    print("[$lookup] 患者完整病历查询")

    # --- 1. 为了演示方便，先随机显示几个存在的名字给用户参考 ---
    try:
        sample_patients = list(db_manager.patients.aggregate([{"$sample": {"size": 3}}]))
        if sample_patients:
            print("\n[演示提示] 数据库中已有患者示例 (可复制以下名字进行测试):")
            for p in sample_patients:
                print(f"   - {p['name']}")
    except Exception:
        pass  # 如果出错不影响主流程

    # --- 2. 获取用户输入 ---
    print("-" * 30)
    target_name = input("请输入要查询的患者姓名: ").strip()

    if not target_name:
        print("[WARN] 姓名不能为空。")
        return

    # --- 3. 第一步：先查找该患者是否存在 ---
    # 注意：这里假设姓名唯一，或者只取匹配到的第一个人
    patient_doc = db_manager.patients.find_one({"name": target_name})

    if not patient_doc:
        print(f"[ERROR] 未找到姓名为 '{target_name}' 的患者，请检查输入。")
        return

    pid = patient_doc['_id']
    print(f"\n[INFO] 正在查询 '{target_name}' (ID: {pid}) 的关联数据...")

    # --- 4. 第二步：构建聚合管道进行多表关联 ---
    pipeline = [
        # 阶段1: 筛选特定 ID 的患者
        {"$match": {"_id": pid}},

        # 阶段2: 关联 appointments 表
        {
            "$lookup": {
                "from": "appointments",  # 目标集合：预约表
                "localField": "_id",  # 本表字段：患者ID
                "foreignField": "patient_id",  # 目标表字段：关联的患者ID
                "as": "medical_history"  # 输出字段名：存入 history 数组
            }
        }
    ]

    # 执行聚合
    results = list(db_manager.patients.aggregate(pipeline))

    # --- 5. 展示结果 ---
    if results:
        p = results[0]
        history = p.get('medical_history', [])

        print("\n" + "=" * 40)
        print(f"患者档案: {p['name']}")
        print("=" * 40)
        print(f"性别: {p['gender']} | 年龄: {p['age']} | 电话: {p['phone']}")
        print(f"住址: {p['address']}")
        print("-" * 40)

        if not history:
            print("暂无就诊记录。")
        else:
            print(f"共发现 {len(history)} 条就诊历史:\n")
            # 按日期降序排列（最近的在前面）
            sorted_history = sorted(history, key=lambda x: x['date'], reverse=True)

            for i, h in enumerate(sorted_history, 1):
                date_str = h['date'].strftime('%Y-%m-%d %H:%M')
                print(f"{i}. [{date_str}] {h['department']}")
                print(f"   诊断: {h['diagnosis']}")
                print(f"   医生: {h['doctor_name']} | 费用: ¥{h['fee']}")
                print(f"   状态: {h['status']}")
    else:
        print("[ERROR] 查询过程中出现异常。")