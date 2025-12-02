"""
    负责连接数据库，对外提供集合对象
"""

import pymongo
from config import MONGO_URI, DB_NAME, COLLECTION_PATIENTS, COLLECTION_APPOINTMENTS

class DBManager:
    def __init__(self):
        try:
            self.client = pymongo.MongoClient(MONGO_URI)
            self.db = self.client[DB_NAME]
            # 初始化集合对象
            self.patients = self.db[COLLECTION_PATIENTS]
            self.appointments = self.db[COLLECTION_APPOINTMENTS]
            print(f"[INFO] 成功连接到数据库: {DB_NAME}")
        except Exception as e:
            print(f"[ERROR] 数据库连接失败: {e}")

# 创建全局单例实例，供其他模块引用
db_manager = DBManager()