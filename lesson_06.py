name:str="小明"
age:int=18
height:float=1.75

def introduce(name:str,age:int)->str:
    return f"我叫{name}，今年{age}岁"

print(introduce(name,age))
print("-----------------------")

class Person:
    def __init__(self,name:str,age:int)->None:
        self.name = name
        self.age = age

    def introduce(self)->str:
        return f"我叫{self.name}，今年{self.age}岁"

person1 = Person("小明", 18)
person2=Person("小红",20)
print(person1.introduce())
print(person2.introduce())
print("-----------------------")

class Product:
    def __init__(self,name:str,price:float,quantity:int)->None:
        self.name=name
        self.price=price
        self.quantity=quantity

    def calculate_total(self)->float:
        return self.price*self.quantity

name='STM32开发版'
price=19.9
quantity=3
product1=Product(name,price,quantity)
print(f"商品名称：{name}\n商品单价：{price}\n购买数量：{quantity}\n商品总价：{product1.calculate_total():.2f}")
