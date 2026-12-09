# ============================================
# pandas 第 2 步：选列、筛选、排序、新增列
# 运行：python 02_select.py
# ============================================

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parent

df = pd.read_csv(BASE_DIR / "students.csv", encoding="utf-8")

print("===== ① 选一列 =====")
print(df["语文"])

print("\n===== ② 选多列 =====")
print(df[["姓名", "语文"]])

print("\n===== ③ 筛选：语文 >= 85 =====")
print(df[df["语文"] >= 85])

print("\n===== ④ 多条件：语文和数学都 >= 85 =====")
print(df[(df["语文"] >= 85) & (df["数学"] >= 85)])

print("\n===== ⑤ 按数学降序排序 =====")
print(df.sort_values("数学", ascending=False))

print("\n===== ⑥ 新增列：总分、平均分 =====")
df["总分"] = df["语文"] + df["数学"] + df["英语"]
df["平均分"] = df["总分"] / 3
print(df)

# ---------- 改一改 ----------
# 1. 筛选出"英语 >= 90"的同学
# 2. 按总分降序排序，找出前三名
# 3. 新增一列"是否及格"：平均分 >= 60 为 True
#    （提示：df["平均分"] >= 60 得到的就是 True/False）
