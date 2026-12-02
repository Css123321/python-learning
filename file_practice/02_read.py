# ============================================
# 第 2 步：读文件
# 运行：python 02_read.py
# 前提：先跑过 01_write.py，确保 note.txt 存在
# ============================================

# 方式一：一次性读全部
with open("note.txt", "r", encoding="utf-8") as f:
    content = f.read()

print("===== 全部内容 =====")
print(content)

# 方式二：按行读（处理大文件时用这个）
print("===== 按行读 =====")
with open("note.txt", "r", encoding="utf-8") as f:
    n = 0
    for line in f:
        n += 1
        print(f"第 {n} 行: {line.strip()}")

print(f"总共 {n} 行")

print(len(content))

# ---------- 改一改 ----------
# 1. 把 f.read() 换成 f.readlines()，看看返回什么类型
# 2. 统计文件里一共有多少个字（提示：len(content)）
# 3. 试试把 02_read.py 里的 note.txt 改成一个不存在的文件名，观察报错
#    （这叫 FileNotFoundError，很常见，不用怕）
