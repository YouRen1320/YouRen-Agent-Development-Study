first="Hello"
second="Python"
print(f"拼接后的字符串是:{first+second},他们的长度是{len(first)+len(second)}")

a=20
b=6
print(f"加:{a+b},减:{a-b},乘:{a*b},除:{a/b}。")
print(f"整除结果:{a//b},取余结果:{a%b},a的平方:{a**2}")

price="19.9"
quantity="3"
price=float(price)
quantity=int(quantity)
total=price*quantity
print(f"商品单价:{price}"
      f"购买数量:{quantity}"
      f"商品总价{total}")



# ==============================
# 练习1：字符串操作
# ==============================

first = "Hello"
second = "Python"

result = first + " " + second

print(f"拼接后的字符串是：{result}")
print(f"字符串长度是：{len(result)}")


# ==============================
# 练习2：数字运算
# ==============================

a = 20
b = 6

print(f"加法：{a + b}")
print(f"减法：{a - b}")
print(f"乘法：{a * b}")
print(f"除法：{a / b}")

print(f"整除结果：{a // b}")
print(f"取余结果：{a % b}")
print(f"a的平方：{a ** 2}")


# ==============================
# 练习3：数据类型转换
# ==============================

price = "19.9"
quantity = "3"

price = float(price)
quantity = int(quantity)

total = price * quantity

print(f"商品单价：{price}")
print(f"购买数量：{quantity}")
print(f"商品总价：{total}")