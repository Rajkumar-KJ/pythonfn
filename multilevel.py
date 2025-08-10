class Grandparent:
    def house(self):
        print("Has a house.")

class Parent(Grandparent):
    def car(self):
        print("Has a car.")

class Child(Parent):
    def bike(self):
        print("Has a bike.")

obj = Child()
obj.house()
obj.car()
obj.bike()
