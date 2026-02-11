#Activity 1:
from abc import ABC, abstractmethod

class Absclass(ABC):

    def print(self,x):
        print("Passed Value:", x)


    def task(self):
        print("You shouldn't be here! >:(")
    
class test_class(Absclass):
    def task(self):
        print("<:)")

test_obj = test_class()
test_obj.task()
test_obj.print(100)

#Activity 2:
from abc import ABC, abstractmethod

class Animal(ABC):

    def move(self):
        pass

class Human(Animal):

    def move(self):
        print("I can speak or talk")

class Dog(Animal):

    def move(self):
        print("I can make humans my slaves")

class Black_Widow_Spider(Animal):

    def move(self):
        print("I can make people regret seeing me")

class Shark(Animal):

    def move(self):
        print("I can eat you, but I'm just lazy.")

class Alien(Animal):

    def move(self):
        print("Gleep Glorp, we can wipe out your population >:)")

print("EVIL INDEX:")

r = Human()
r.move()

k = Dog()
k.move()

b = Black_Widow_Spider()
b.move()

z = Shark()
z.move()

a = Alien()
a.move()

#Activity 3:
class India():
    def capital(self):
        print("New Delhi is the capital of India.")

    def language(self):
        print("Hindi is the most widely spoken language of India.")

    def type(self):
        print("India is a developing country.")

class USA():
    def capital(self):
        print("Washington, D.C is the capital of the USA")

    def language(self):
        print("English is the primary language of USA.")

    def type(self):
        print("USA is a developed country.")

obj_ind = India()
obj_usa = USA()

for country in (obj_ind, obj_usa):
    country.capital()
    country.language()
    country.type()