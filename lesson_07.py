class Animal:
    def eat(self):
        print("动物正在吃东西")

class Dog(Animal):
    def bark(self):
        print("小狗正在叫")

dog1=Dog()
dog1.eat()
dog1.bark()