# Python 基本语法速览

这是一份简明的 Python 语法参考，适合新手快速上手并用于练习。

## 1. 运行与环境
- 交互式 REPL：在终端运行 `python` 或 `python3`。
- 运行脚本：`python script.py`。
- 推荐使用虚拟环境：

```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
\.venv\Scripts\activate    # Windows PowerShell
pip install -r requirements.txt
```

## 2. 变量与基本类型

```python
# 赋值与类型
x = 10           # int
f = 3.14         # float
name = "小明"    # str
flag = True      # bool
nums = [1,2,3]   # list
tpl = (1,2)      # tuple
cfg = {'a':1}    # dict
```

常用操作：索引、切片、字典查找、成员运算（`in`）、长度 `len()`。

## 3. 控制流

```python
if x > 0:
    print("正数")
elif x == 0:
    print("零")
else:
    print("负数")

for i in range(5):
    print(i)

while cond:
    do_something()
    break
```

注意缩进（通常 4 个空格），缩进错误会导致 `IndentationError`。

## 4. 函数

```python
def greet(name: str) -> str:
    """返回打招呼字符串"""
    return f"你好，{name}!"

print(greet('小张'))
```

关键点：参数、返回类型提示（可选）、文档字符串 `"""`。

## 5. 列表推导与生成器

```python
squares = [x*x for x in range(5)]
evens = (x for x in range(10) if x%2==0)  # 生成器
```

列表推导速度通常优于循环构造，生成器节省内存。

## 6. 类与面向对象

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return f"{self.name} 汪汪!"

d = Dog('小白')
print(d.bark())
```

## 7. 模块与包

- 将常用函数放到 `.py` 文件中，通过 `import` 使用。
- 包是目录必须含 `__init__.py`（Python 3.3+ 可选）。

```python
from mymodule import func
import os, sys
```

## 8. 文件读写

```python
with open('data.txt', 'r', encoding='utf-8') as f:
    text = f.read()

with open('out.txt', 'w', encoding='utf-8') as f:
    f.write('hello')
```

## 9. 异常处理

```python
try:
    1/0
except ZeroDivisionError as e:
    print('除以零错误', e)
finally:
    print('总会执行')
```

## 10. 常用标准库和第三方包
- 标准库：`os`, `sys`, `json`, `datetime`, `collections`, `itertools`。
- 第三方：`numpy`, `pandas`, `matplotlib`, `scikit-learn`, `torch`。

安装包：`pip install 包名`。

## 11. 调试与交互
- 在 VS Code 中：使用 Run & Debug（断点）查看变量。
- Notebook：使用 `display()` 或在单元最后一行直接写表达式来渲染输出。

示例显示图片：

```python
from PIL import Image
from IPython.display import display
img = Image.open('data/hymenoptera_data/train/ants/0013035.jpg')
display(img)
```

## 12. 小建议
- 多用 REPL / Notebook 交互试验小段代码。
- 养成写函数和单元测试的习惯。
- 阅读官方文档和 PEP8 风格指南。

---
文件位置：python_basics.md
