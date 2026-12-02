# 文件读写 · 阶梯练习包

## 怎么用

1. 在 VS Code 终端里先进入这个目录：

```powershell
cd file_practice
```

2. 按编号顺序运行，**一次只跑一个**：

```powershell
python 01_write.py
python 02_read.py
python 03_append.py
python 04_list_to_file.py
python 05_word_freq_file.py
```

3. 每跑完一个，去左侧资源管理器**亲眼看看生成的文件**。
4. 每个脚本最后都有「改一改」，改完再跑一遍。

> ⚠️ 一定要先 `cd file_practice` 再运行，否则生成的 txt 会出现在上一级目录。
> 这是非常重要的一课：**相对路径 = 相对于你运行命令时所在的目录。**

## 每一步练什么

| 文件 | 练的内容 | 生成的文件 |
|---|---|---|
| `01_write.py` | 写文件（模式 w） | `note.txt` |
| `02_read.py` | 读全部 + 按行读 | 读取 note.txt |
| `03_append.py` | 对比 w 和 a | `test_append.txt` |
| `04_list_to_file.py` | 列表 ↔ 文件 | `scores.txt` |
| `05_word_freq_file.py` | 综合：词频统计存文件 | `word_count.txt` |

## 三个必须记住的模板

```python
# 写
with open("a.txt", "w", encoding="utf-8") as f:
    f.write("内容\n")

# 读全部
with open("a.txt", "r", encoding="utf-8") as f:
    content = f.read()

# 按行读
with open("a.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

## 常见报错

| 报错 | 原因 |
|---|---|
| `FileNotFoundError` | 要读的文件不存在（或目录不对） |
| `UnicodeDecodeError` | 读写编码不一致，检查 `encoding="utf-8"` |
| 文件内容没变化 | 用的 `"w"` 清空了，改用 `"a"` 追加 |

## 说明

生成的 `.txt` 是运行产物，已经在 `.gitignore` 里忽略，不需要提交到 GitHub。
