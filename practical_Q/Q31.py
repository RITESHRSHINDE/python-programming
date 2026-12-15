class parent1:
    def parent1(self):
        print("This is parent2 class")

class parent2:
    def parent2(self):
        print("This is parent2 class")

class Child(parent1, parent2):
    def child(self):
        print("This is Child class")

obj = Child()

obj.parent1()
obj.parent2()
obj.child()