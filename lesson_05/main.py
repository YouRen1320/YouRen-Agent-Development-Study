"""根据第 5 课笔记整理的示例。"""

import math
from calculator import add, subtract, multiply


def show_division(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("错误：除数不能为零")
    else:
        print(result)
    finally:
        print("计算程序结束")


print(math.sqrt(36), math.pow(2, 5), math.ceil(3.6), math.floor(3.6))
print(add(20, 5), subtract(20, 5), multiply(20, 5))
show_division(10, 0)
show_division(10, 2)
