"""
    处理复杂的聚合统计逻辑
    业务层 - MapReduce
"""

from bson.code import Code
from database import db_manager

def run_gender_distribution_mr():
    """
    使用 MapReduce 统计患者性别分布
    """
    print("-" * 30)
    print("[MapReduce] 统计患者性别比例")

    # 1. Map 函数: 遍历每个文档，发射 (gender, 1)
    map_func = Code("""
        function () {
            emit(this.gender, 1);
        }
    """)

    # 2. Reduce 函数: 将 key 相同的 values 累加
    reduce_func = Code("""
        function (key, values) {
            return Array.sum(values);
        }
    """)

    try:
        # 使用 command 方法执行原生 MapReduce
        result = db_manager.db.command({
            "mapReduce": "patients",
            "map": map_func,
            "reduce": reduce_func,
            "out": {"inline": 1}
        })

        # 从结果集合中读取数据
        print("统计结果：")
        for doc in result["results"]:
            print(f"   性别: {doc['_id']} -> 人数: {int(doc['value'])}")

    except Exception as e:
        print(f"[ERROR] MapReduce 执行失败: {e}")