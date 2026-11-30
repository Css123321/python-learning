#回文联系
wrod = input("请输入一个词 ").lower() .strip()
if wrod == wrod[::-1]:
    print("是回文")
else:
    print("不是回文")