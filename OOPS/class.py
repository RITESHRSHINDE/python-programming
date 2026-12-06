# a class is a blue print or templete 
# used to create object.it defines the properties (variables) and 
#behaviours (methods) of objects.


class student:


    def __init__(self,name,rollnum):
        self.name = name
        self.rollnum = rollnum

s1 = student("viit",1)
s2 = student("baramati",2)
print(s1.name)
print(s1.rollnum)
print(s2.name)
print(s2.rollnum)
