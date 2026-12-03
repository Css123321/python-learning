scores = [90, 85, 77, 92, 60]

# ① 写入：每个元素一行（数字要转成字符串才能写）
with open ("scores.txt","w",encoding="utf-8")as f:
    for s in scores:
        f.write(f"{s}\n")
print("写完发给:scores.txt")

# ② 读回：每行转回数字，放进新列表
new_scores = []
with open ("scores.txt","r",encoding="utf-8")as f:
    for line in f:
        new_scores.append(int(f"{line.strip()}"))
print