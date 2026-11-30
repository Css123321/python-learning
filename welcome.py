#用户输入名字（可能带前后空格、大小写乱）
s = input("请用户输入名字: ")

#用 strip() 去空格、title() 规范大小写
sa =s.strip().title()

#输出 Hello, Xiaoming
print(f"Hello, {sa}")