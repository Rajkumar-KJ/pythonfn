class Parent:
    def family_name(self):
        print("Family name is Smith.")

class Child1(Parent):
    def hobby(self):
        print("Plays football.")

class Child2(Parent):
    def skill(self):
        print("Good at painting.")

obj1 = Child1()
obj2 = Child2()

obj1.family_name()
obj1.hobby()

obj2.family_name()
obj2.skill()
