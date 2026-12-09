# ============================================
# pandas 第 3 步：分组统计（数据分析的灵魂）
# 运行：python 03_groupby.py
# ============================================

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parent

df = pd.read_csv(BASE_DIR / "students.csv", encoding="utf-8")
df["总分"] = df["语文"] + df["数学"] + df["英语"]
df["平均分"] = df["总分"] / 3

print("===== ① 每个班的人数 =====")
print(df.groupby("班级")["姓名"].count())

print("\n===== ② 每个班的各科平均分 =====")
print(df.groupby("班级")[["语文", "数学", "英语", "平均分"]].mean())

print("\n===== ③ 总分排名前 3 =====")
print(df.sort_values("总分", ascending=False).head(3)[["姓名", "班级", "总分"]])

print("\n===== ④ 全班的平均分 =====")
print(f"平均分：{df['平均分'].mean():.2f}")

# ---------- 改一改 ----------
# 1. 按班级求"总分"的最大值（提示：.max()）
# 2. 找出平均分最高的同学
# 3. 试试 df.groupby("班级")["总分"].sum()，看看每班总分
