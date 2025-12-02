"""
    专门用于性能对比测试
"""

import time
import pymongo
from database import db_manager


def test_indexing_performance():
    """
    性能优化测试：对比有无索引下的查询速度
    """
    print("-" * 30)
    print("[性能测试] 索引优化对比实验")

    target_diagnosis = "高血压"

    # 步骤 1: 确保无索引环境
    db_manager.appointments.drop_indexes()
    print("1. 已删除所有自定义索引，当前为原始状态。")

    # 步骤 2: 无索引查询测试
    print(f"2. 执行全表扫描查询 (Condition: diagnosis='{target_diagnosis}')...")
    start_time = time.time()
    # 使用 explain 获取详细计划
    explain_no = db_manager.appointments.find({"diagnosis": target_diagnosis}).explain()
    duration_no = (time.time() - start_time) * 1000

    scan_docs_no = explain_no['executionStats']['totalDocsExamined']
    print(f"   -> 耗时: {duration_no:.2f} ms")
    print(f"   -> 扫描文档数: {scan_docs_no} (效率低)")

    # 步骤 3: 创建索引
    print("3. 正在为 'diagnosis' 字段创建索引...")
    db_manager.appointments.create_index([("diagnosis", pymongo.ASCENDING)])
    print("   -> 索引创建成功。")

    # 步骤 4: 有索引查询测试
    print(f"4. 执行索引扫描查询...")
    start_time = time.time()
    explain_yes = db_manager.appointments.find({"diagnosis": target_diagnosis}).explain()
    duration_yes = (time.time() - start_time) * 1000

    scan_docs_yes = explain_yes['executionStats']['totalDocsExamined']
    print(f"   -> 耗时: {duration_yes:.2f} ms")
    print(f"   -> 扫描文档数: {scan_docs_yes} (效率高)")

    # 结论
    improvement = (duration_no - duration_yes) / duration_no * 100 if duration_no > 0 else 0
    print(f"\n[结论] 建立索引后，性能提升约 {improvement:.1f}%，扫描量从 {scan_docs_no} 降至 {scan_docs_yes}。")