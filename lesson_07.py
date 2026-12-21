"""第 7 课练习。题目见 notes/07-继承与封装.md。

每次只做一题。把对应的 pass 换成自己的代码，再取消该题下方试运行代码的注释。
继承关系、super() 和判断逻辑请自己填写。
"""


# 第 1 题  让 Dog 复用 Animal 的 eat 方法
class Animal:
    def eat(self) -> None:
        pass


class Dog:  # TODO 修改这一行，指定父类
    def bark(self) -> None:
        pass


# dog = Dog()
# dog.eat()
# dog.bark()


# 第 2 题  把姓名、年龄和学号组合成一句自我介绍
class Person:
    def __init__(self, name: str, age: int) -> None:
        pass

    def introduce(self) -> str:
        pass


class Student:  # TODO 修改这一行，指定父类
    def __init__(self, name: str, age: int, student_id: str) -> None:
        pass

    def introduce(self) -> str:
        pass


# student = Student("小明", 18, "2026001")
# print(student.introduce())


# 第 3 题  存取款之前检查金额，操作失败时余额不变
class BankAccount:
    def __init__(self, owner: str, balance: float) -> None:
        pass

    def deposit(self, amount: float) -> None:
        pass

    def withdraw(self, amount: float) -> None:
        pass

    def get_balance(self) -> float:
        pass


# account = BankAccount("小明", 1000)
# account.deposit(500)
# account.withdraw(200)
# print(account.get_balance())
# account.withdraw(2000)
# print(account.get_balance())
