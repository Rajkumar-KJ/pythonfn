class Father:
    def skills(self):
        print("Can drive a car.")

class Mother:
    def cooking(self):
        print("Can cook food.")

class Child(Father, Mother):
    def own_skill(self):
        print("Can play guitar.")

obj = Child()
obj.skills()
obj.cooking()
obj.own_skill()
