# ============================================
# Series 常用方法速查（跑一遍就懂）
# 运行：python Pandas/day02_series_methods.py
# ============================================
import pandas as pd

# ---------- 1. 创建 ----------
# Series = 一列数据 + 一个索引
s = pd.Series(
    [90, 85, 77, 92, 60],
    index=["张三", "李四", "王五", "赵六", "钱七"],
    name="语文",
)
print("===== 1. Series 长这样 =====")
print(s)

# 用字典创建（键自动变成索引）
s2 = pd.Series({"一班": 3, "二班": 3, "三班": 2})
print("\n用字典创建：")
print(s2)

# ---------- 2. 属性 ----------
print("\n===== 2. 属性 =====")
print("索引 index :", s.index.tolist())
print("值 values :", s.values)
print("类型 dtype:", s.dtype)
print("形状 shape:", s.shape)
print("元素个数  :", s.size)
print("名字 name :", s.name)

# ---------- 3. 访问数据 ----------
print("\n===== 3. 访问 =====")
print("按标签 s['张三']   :", s["张三"])
print("按位置 s.iloc[0]   :", s.iloc[0])
print("取多个 s[['张三','李四']]:")
print(s[["张三", "李四"]])
print("前 2 个 head(2):")
print(s.head(2))
print("切片 s['张三':'王五']:")
print(s["张三":"王五"])

# ---------- 4. 统计方法 ----------
print("\n===== 4. 统计 =====")
print("总分 sum      :", s.sum())
print("平均 mean     :", s.mean())
print("最高 max      :", s.max())
print("最低 min      :", s.min())
print("中位数 median :", s.median())
print("标准差 std    :", round(s.std(), 2))
print("个数 count    :", s.count())

print("\ndescribe() 一次给你 8 个统计量：")
print(s.describe())

# ---------- 5. 运算与筛选 ----------
print("\n===== 5. 运算与筛选 =====")
print("每个加 5  s + 5：")
print(s + 5)
print("\n大于 85 的：")
print(s[s > 85])
print("\n是否及格：")
print(s >= 60)

# ---------- 6. 排序 ----------
print("\n===== 6. 排序 =====")
print("按值降序 sort_values(ascending=False)：")
print(s.sort_values(ascending=False))
print("\n按索引排序 sort_index()：")
print(s.sort_index())

# ---------- 7. 计数 / 去重（常用于分类数据）----------
print("\n===== 7. value_counts / unique =====")
banji = pd.Series(["一班", "二班", "一班", "三班", "一班"])
print("每个班级出现几次 value_counts()：")
print(banji.value_counts())
print("有哪些不同值 unique()：", banji.unique())
print("不同值的个数 nunique()：", banji.nunique())

# ---------- 8. 缺失值 ----------
print("\n===== 8. 缺失值处理 =====")
n = pd.Series([90, None, 77])
print("原数据：")
print(n)
print("哪些是缺失 isna()：")
print(n.isna())
print("填充 fillna(0)：")
print(n.fillna(0))
print("删掉缺失 dropna()：")
print(n.dropna())

# ---------- 9. 类型转换 ----------
print("\n===== 9. 转换 =====")
print("转成小数 astype(float)：")
print(s.astype(float))
print("转成列表 to_list()：", s.to_list())
print("转成字典 to_dict()：", s.to_dict())
