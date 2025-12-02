"""
    处理复杂的聚合统计逻辑
    业务层 - 聚合管道
"""

from database import db_manager


def analyze_department_revenue():
    """
    使用 Aggregation Pipeline 统计各科室营收
    """
    print("-" * 30)
    print("[聚合分析] 各科室营收与接诊量统计")

    pipeline = [
        {
            "$group": {
                "_id": "$department",
                "total_revenue": {"$sum": "$fee"},
                "avg_fee": {"$avg": "$fee"},
                "patient_count": {"$sum": 1}
            }
        },
        {"$sort": {"total_revenue": -1}}  # 按营收倒序
    ]

    try:
        results = list(db_manager.appointments.aggregate(pipeline))

        # 格式化输出表格
        print(f"{'科室名称':<10} | {'总营收 (元)':<12} | {'平均费用':<10} | {'接诊人数':<8}")
        print("-" * 55)
        for doc in results:
            print(
                f"{doc['_id']:<12} | {doc['total_revenue']:<15.2f} | {doc['avg_fee']:<12.2f} | {doc['patient_count']:<8}")

        return results  # 返回数据供可视化模块使用
    except Exception as e:
        print(f"[ERROR] 聚合查询出错: {e}")
        return []