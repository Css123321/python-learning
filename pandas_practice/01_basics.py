# ============================================
# pandas 第 1 步：把 CSV 读进来，看懂它
# 运行：先 cd pandas_practice，再 python 01_basics.py
# ============================================

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parent

# 读 CSV 成一个"表格"（DataFrame）
# encoding="utf-8" 和文件读写课里学到的一样，防止中文乱码
df = pd.read_csv(BASE_DIR / "students.csv", encoding="utf-8")

print("===== 前 3 行 =====")
print(df.head(3))

print("\n===== 后 2 行 =====")
print(df.tail(2))

print("\n===== 形状（行数, 列数）=====")
print(df.shape)

print("\n===== 所有列名 =====")
print(df.columns.tolist())

print("\n===== 每列的数据类型 =====")
print(df.dtypes)

print("\n===== 数值列的统计概览 =====")
print(df.describe())

# ---------- 改一改 ----------
# 1. 把 head(3) 改成 head()，默认显示几行？
# 2. print(df) 直接打印整个表格看看
# 3. 想想：shape 返回的 (8, 5) 分别代表什么？
