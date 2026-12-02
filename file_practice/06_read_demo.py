# ============================================
# 综合练习：写 + 读 + 追加（自己写的完整版）
# 运行：先 cd file_practice，再 python 06_read_demo.py
# ============================================

# ① 写文件（w 模式：会清空重写）
with open("note.txt", "w", encoding="utf-8") as f:
    f.write("您好\n")
    f.write("学习 Python\n")
    f.write("练习读写文件并且去晾衣服\n")
    f.write("月薪过万\n")
print("写入成功")

# ② 一次性读全部
with open("note.txt", "r", encoding="utf-8") as f:
    content = f.read()
print("--- 全部内容 ---")
print(content)
print(f"（共 {len(content)} 个字符）")

# ③ 按行读
print("--- 按行读 ---")
with open("note.txt", "r", encoding="utf-8") as f:
    n = 0
    for line in f:
        n += 1
        print(f"{n}: {line.strip()}")
print(f"总共 {n} 行")

# ④ 对比 w（清空）和 a（追加）
with open("css.txt", "w", encoding="utf-8") as f:
    f.write("css很帅\n")
    f.write("css超级帅\n")

with open("css.txt", "w", encoding="utf-8") as f:      # w：清空重写
    f.write("css无敌帅\n")

with open("css.txt", "a", encoding="utf-8") as f:      # a：末尾追加
    f.write("css最帅了\n")

# ⑤ 读出来验证
with open("css.txt", "r", encoding="utf-8") as f:
    print("--- css.txt 最终内容 ---")
    print(f.read())
