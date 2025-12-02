"""
    存放所有的配置项，方便统一管理
"""

# 数据库连接设置
MONGO_URI = "mongodb://root:123456@localhost:27017/"
DB_NAME = "smart_healthcare"

# 集合名称
COLLECTION_PATIENTS = "patients"
COLLECTION_APPOINTMENTS = "appointments"

# 模拟数据设置
GENERATE_COUNT = 1500  # 生成多少条患者数据

# 医疗业务常量
DEPARTMENTS = ['心内科', '呼吸科', '骨科', '儿科', '妇科', '神经内科', '消化内科', '中医科']
DIAGNOSES = ['高血压', '支气管炎', '骨折', '流感', '胃炎', '偏头痛', '冠心病', 'II型糖尿病', '失眠症']

