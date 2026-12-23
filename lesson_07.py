class Animal:
    def eat(self):
        print("动物正在吃东西")


class Dog(Animal):
    def bark(self):
        print("小狗正在叫")


dog1 = Dog()
dog1.eat()
dog1.bark()
print("-------------------------------------------------------------------")


class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def introduce(self):
        return f"我叫{self.name}，今年{self.age}岁"


class Student(Person):
    def __init__(self, name: str, age: int, student_id: str):
        super().__init__(name, age)
        self.student_id = student_id

    def introduce(self):
        return f"{super().introduce()}，学号是{self.student_id}"


student = Student("小明", 18, "2026001")
print(student.introduce())
print("-------------------------------------------------------------------")


class BankAccount:
    def __init__(self, owner: str, balance: int):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount: int):
        if amount <= 0:
            print("存款金额必须大于0")
            return

        self.__balance += amount
        print("存款成功")

    def withdraw(self, amount: int):
        if amount <= 0:
            print("取款金额必须大于0")
            return

        if self.__balance < amount:
            print("余额不足，取款失败")
            return

        self.__balance -= amount
        print("取款成功")

    def get_balance(self) -> int:
        return self.__balance


account = BankAccount("小明", 1000)
account.deposit(500)
account.withdraw(200)
print(account.get_balance())
account.withdraw(2000)
print(account.get_balance())
print("-------------------------------------------------------------------")
account.deposit(0)
account.withdraw(-100)
account.withdraw(1300)
account.withdraw(1)
