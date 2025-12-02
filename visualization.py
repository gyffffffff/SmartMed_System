"""
    负责画图
"""

import matplotlib.pyplot as plt
import pandas as pd
import platform


def plot_department_stats(data):
    """
    将聚合分析结果绘制成柱状图
    """
    if not data:
        print("[WARN] 无数据用于绘图")
        return

    print("-" * 30)
    print("[可视化] 正在生成图表 'dept_analysis.png' ...")

    # 转为 Pandas DataFrame 方便处理
    df = pd.DataFrame(data)

    # 字体配置：解决中文乱码问题
    system_name = platform.system()
    if system_name == "Windows":
        plt.rcParams['font.sans-serif'] = ['SimHei']
    elif system_name == "Darwin":  # Mac
        plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
    else:
        plt.rcParams['font.sans-serif'] = ['DejaVu Sans']  # Linux fallback

    plt.rcParams['axes.unicode_minus'] = False

    # 创建画布
    fig, ax1 = plt.subplots(figsize=(10, 6))

    # 绘制双轴图：柱状图（人数）+ 折线图（营收）
    color = 'tab:blue'
    ax1.set_xlabel('科室')
    ax1.set_ylabel('就诊人数', color=color)
    ax1.bar(df['_id'], df['patient_count'], color=color, alpha=0.6, label='就诊人数')
    ax1.tick_params(axis='y', labelcolor=color)

    ax2 = ax1.twinx()  # 共享x轴
    color = 'tab:red'
    ax2.set_ylabel('总营收 (元)', color=color)
    ax2.plot(df['_id'], df['total_revenue'], color=color, marker='o', linestyle='-', linewidth=2, label='总营收')
    ax2.tick_params(axis='y', labelcolor=color)

    plt.title('智慧医疗数据分析 - 科室综合统计')
    fig.tight_layout()

    # 保存图片
    filename = 'img/dept_analysis.png'
    plt.savefig(filename)
    print(f"[SUCCESS] 图表已保存至项目根目录: {filename}")
    # plt.show() # 如需弹窗显示可取消注释