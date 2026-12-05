def greet(name):
    print(f"你好，{name}")

greet("小明")
greet("小李")
greet("小王")

def add(a,b):
    return a+b

sum=add(10,20)
print(f"计算结果:{sum}")

def calculate_total(price,quantity):
    return price*quantity

price=19.9
quantity=3
calculate_total=calculate_total(price,quantity)
print(f"商品单价：{price}\n购买数量：{quantity}\n商品总价：{calculate_total:.2f}")