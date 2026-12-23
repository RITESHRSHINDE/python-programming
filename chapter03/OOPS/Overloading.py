class number:
    def __init__(self,marks):
        self.marks = marks
    def __mul__(self, other):
        return self.marks * other.marks
        
s1 = number(5)
s2= number(6)

print(s1 * s2)
