import sys
from data_generator import run_data_generation
from analysis_pipeline import analyze_department_revenue
from analysis_mapreduce import run_gender_distribution_mr
from query_lookup import query_patient_full_history
from performance_test import test_indexing_performance
from visualization import plot_department_stats


def print_menu():
    print("\n" + "=" * 50)
    print("   智慧医疗 MongoDB 大数据分析系统")
    print("=" * 50)
    print("1. [数据层] 初始化/重置模拟数据 (1500+条)")
    print("2. [业务层] 聚合分析: 科室营收与人流")
    print("3. [表现层] 数据可视化: 生成统计图表")
    print("4. [业务层] MapReduce: 患者性别统计")
    print("5. [业务层] 多表关联: 患者全视图查询")
    print("6. [优化层] 索引性能压力测试")
    print("0. 退出系统")
    print("-" * 50)


def main():
    # 缓存分析结果用于绘图
    last_analysis_result = []

    while True:
        print_menu()
        choice = input("请输入功能序号: ").strip()

        if choice == '1':
            run_data_generation()

        elif choice == '2':
            last_analysis_result = analyze_department_revenue()

        elif choice == '3':
            if not last_analysis_result:
                print("[INFO] 请先执行功能 '2' 获取分析数据。")
                # 自动执行一次分析以便绘图
                last_analysis_result = analyze_department_revenue()
            plot_department_stats(last_analysis_result)

        elif choice == '4':
            run_gender_distribution_mr()

        elif choice == '5':
            query_patient_full_history()

        elif choice == '6':
            test_indexing_performance()

        elif choice == '0':
            print("感谢使用，再见！")
            sys.exit()
        else:
            print("输入无效，请重新输入。")


if __name__ == "__main__":
    main()