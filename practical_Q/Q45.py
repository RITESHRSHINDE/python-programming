class Student:

    def __init__(self, rollno, name):
        self.rollno = rollno
        self.name = name

    def display(self):
        print("Roll Number:", self.rollno)
        print("Name:", self.name)


s1 = Student(101, "Shubham")

s1.display()