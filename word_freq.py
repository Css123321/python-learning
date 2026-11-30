text = input("请输入一句话: ").lower()

for p in [",", ".", "!", "?", ";"]:
    text = text.replace(p, " ")

words = text.split()
count = {}

for w in words:
    count[w] = count.get(w, 0) + 1

print(count)