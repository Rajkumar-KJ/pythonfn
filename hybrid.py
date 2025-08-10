class Base:
    def base_method(self):
        print("Base class method.")

class Child1(Base):
    def child1_method(self):
        print("Child1 method.")

class Child2(Base):
    def child2_method(self):
        print("Child2 method.")


class Child3(Child1, Child2):
    def child3_method(self):
        print("Child3 method.")

obj = Child3()
obj.base_method()    
obj.child1_method()   
obj.child2_method()   
obj.child3_method()   
