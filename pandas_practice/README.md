# 数据分析 · pandas 入门练习包

## 准备（已完成）

pandas、matplotlib 已经装好了，不用再装。

## 怎么用

```powershell
cd pandas_practice
python 01_basics.py
python 02_select.py
python 03_groupby.py
```

## 数据文件

`students.csv` —— 8 个学生、3 个班级、3 科成绩：

| 姓名 | 班级 | 语文 | 数学 | 英语 |
|---|---|---|---|---|
| 张三 | 一班 | 90 | 85 | 77 |
| ... | ... | ... | ... | ... |

## 每一步练什么

| 文件 | 内容 |
|---|---|
| `01_basics.py` | 读取、看前几行、形状、列名、类型、统计概览 |
| `02_select.py` | 选列、筛选、多条件、排序、新增计算列 |
| `03_groupby.py` | 分组统计（按班级求平均、排名） |

## 三个最常用的 pandas 写法

```python
import pandas as pd

df = pd.read_csv("students.csv", encoding="utf-8")   # 读表格
df.head()                                            # 看前 5 行
df[df["语文"] >= 85]                                 # 筛选
df.sort_values("数学", ascending=False)              # 排序
df.groupby("班级")["语文"].mean()                    # 分组求平均
```

## 和文件读写课的关系

以前你手写 `open` + `split` + `int()` 处理数据，现在 `read_csv` 一行搞定——
**pandas 就是"把文件读写 + 列表 + 字典"打包好的高级工具。**

## 小提示

- CSV 用 Excel 直接打开可能中文乱码，用 pandas 读没问题
- 如果报 `ModuleNotFoundError: No module named 'pandas'`，检查是不是用对了 Python
  （本机是 `E:\DevTools\python314\python.exe`）
