#__init__() is automatically called when an object is created.
#self refers to the current object.
#It initializes the object's attributes.

class student:
    def __init__(self,name,age):
        self.name = name
        self.age = age 
  
    def display(self):
        print("name: ",self.name)
        print("age : ", self.age )

s1= student("ritesh",21)
s2= student("abhishek",22)
s1.display()
s2.display()