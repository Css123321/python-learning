# ============================================
# 第 4 步：列表 <-> 文件
# 运行：python 04_list_to_file.py
# 目标：把列表存进文件，再原样读回来
# 这是"数据持久化"的核心思路
# ============================================

scores = [90, 85, 77, 92, 60]

# ① 写入：每个元素一行（数字要转成字符串才能写）
with open("scores.txt", "w", encoding="utf-8") as f:
    for s in scores:
        f.write(f"{s}\n")

print("写入完成：scores.txt")

# ② 读回：每行转回数字，放进新列表
new_scores = []
with open("scores.txt", "r", encoding="utf-8") as f:
    for line in f:
        new_scores.append(int(line.strip()))

print("读回来的列表：", new_scores)
print("总和：", sum(new_scores))
print("平均：", sum(new_scores) / len(new_scores))

# ---------- 改一改 ----------
# 1. 把 scores 换成你自己的 5 个成绩
# 2. 写入时故意去掉 \n，看看读回来会怎样
#    （提示：所有数字会挤在一行，int("90 85 77") 会报错）
# 3. 改成用 a 模式追加，运行两次，看看文件里有多少行
