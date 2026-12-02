# ============================================
# 第 3 步：对比模式 "w" 和 "a"
# 运行：python 03_append.py
# 目标：亲眼看到 w 会清空、a 会保留
# ============================================

# ① 用 "w" 写入两行
with open("test_append.txt", "w", encoding="utf-8") as f:
    f.write("A\n")
    f.write("B\n")

# ② 再用 "w" 写一行 —— 看看原来的 A、B 还在不在？
with open("test_append.txt", "w", encoding="utf-8") as f:
    f.write("C\n")

with open("test_append.txt", "r", encoding="utf-8") as f:
    print("用 w 再写之后，文件内容是：", repr(f.read()))

# ③ 用 "a" 追加一行 —— 原来的 C 应该还在
with open("test_append.txt", "a", encoding="utf-8") as f:
    f.write("D\n")

with open("test_append.txt", "r", encoding="utf-8") as f:
    print("用 a 追加之后，文件内容是：", repr(f.read()))

# ---------- 结论 ----------
# "w"：清空原内容，从头写
# "a"：保留原内容，写到末尾
#
# 想一想：
# 记录日志、记账这类场景，应该用哪个模式？
