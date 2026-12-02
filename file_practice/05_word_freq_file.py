# ============================================
# 第 5 步（综合）：词频统计 + 保存到文件
# 运行：python 05_word_freq_file.py
# 目标：统计单词出现次数，按次数排序后写入文件
# ============================================

text = "The cat, the dog! The end. The cat is here."

# ① 统一小写，去掉标点（替换成空格）
text = text.lower()
for p in [",", ".", "!", "?", ";"]:
    text = text.replace(p, " ")

# ② 切成单词，统计词频
words = text.split()
count = {}
for w in words:
    count[w] = count.get(w, 0) + 1

print("统计结果：", count)

# ③ 按次数从高到低排序
# lambda 暂时照抄，作用是"按第 2 个元素（次数）排序"
items = sorted(count.items(), key=lambda x: x[1], reverse=True)

# ④ 写入文件
with open("word_count.txt", "w", encoding="utf-8") as f:
    for word, times in items:
        f.write(f"{word}: {times}\n")

print("\n已保存到 word_count.txt：")
with open("word_count.txt", "r", encoding="utf-8") as f:
    print(f.read())

# ---------- 改一改 ----------
# 1. 把 text 换成一段更长的英文（或中文）
# 2. 试试 reverse=False，看排序反过来是什么样
# 3. 统计结果里，出现最多的词是谁？
