# 🏥 简易的智慧医疗分析系统

> 基于 MongoDB + Python 的医疗数据建模、聚合分析与可视化综合系统。

## 📖 项目简介

系统模拟了一个真实的智慧医疗场景，能够生成海量患者与诊疗记录数据，并利用 MongoDB 强大的 **Aggregation Pipeline**、**MapReduce** 及 **$lookup** 多表关联功能进行深度的业务数据分析。此外，项目还包含索引性能优化对比实验及 Matplotlib 数据可视化功能。

## 📂 项目目录结构

```text
SmartMed_System/
│
├── config.py               # [配置层] 数据库连接串、常量与全局配置
├── database.py             # [持久层] MongoDB 连接池管理 (单例模式)
├── data_generator.py       # [数据层] 模拟数据生成器 (ETL过程)
│
├── analysis_pipeline.py    # [业务层] 聚合管道分析逻辑
├── analysis_mapreduce.py   # [业务层] MapReduce 统计逻辑
├── query_lookup.py         # [业务层] 多表关联查询逻辑
├── performance_test.py     # [优化层] 索引性能压力测试
│
├── visualization.py        # [表现层] Matplotlib 图表绘制模块
├── main.py                 # [入口] 命令行交互主程序
│
└── README.md               # 项目说明文档
```

## 🛠️ 环境依赖与安装

在运行本项目前，请确保已安装 MongoDB 服务并启动。

### 1. 软件环境
*   Python 3.8+
*   MongoDB 4.0+

### 2. 安装 Python 依赖库
请在终端/命令行中执行以下命令安装所需库：

```bash
pip install pymongo faker pandas matplotlib
```

## 🚀 快速开始 (Quick Start)

1.  **启动 MongoDB 服务**
    确保本地 MongoDB 服务运行在默认端口 `27017`，根据情况更改 `config.py`

2.  **运行主程序**
    进入项目目录，运行 `main.py`：

    ```bash
    python main.py
    ```

3.  **操作指南**
    系统启动后将显示交互式菜单，建议按以下顺序操作：
    *   输入 `1`：初始化模拟数据（首次运行必须执行）。
    *   输入 `2`：查看科室营收聚合分析表格。
    *   输入 `3`：生成可视化图表（将在`img`目录下生成 `dept_analysis.png`）。
    *   输入 `4`：患者性别统计。
    *   输入 `5`：查看多表关联查询结果。
    *   输入 `6`：运行索引优化对比测试。
    *   输入 `0`：退出系统。

## 📊 运行截图示例

### 1. 命令行交互界面
![img.png](img/img.png)

### 2. 可视化分析结果
生成的图表 `dept_analysis.png` 示例：
![dept_analysis.png](img%2Fdept_analysis.png)

## 📝 课程设计信息

*   **课程名称：** 分析型大数据系统
*   **数据库：** MongoDB
*   **开发语言：** Python (Pymongo)
*   **作者：** gyffffffff
*   **日期：** 2025年12月2日
