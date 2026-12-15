from datetime import date

class Person:

    def __init__(self, name, country, dob):
        self.name = name
        self.country = country
        self.dob = dob

    def calculate_age(self):
        today = date.today()

        age = today.year - self.dob.year

        if (today.month, today.day) < (self.dob.month, self.dob.day):
            age = age - 1

        return age


name = input("Enter name: ")
country = input("Enter country: ")
day = int(input("Enter birth day: "))
month = int(input("Enter birth month: "))
year = int(input("Enter birth year: "))

dob = date(year, month, day)

p = Person(name, country, dob)

print("\nPerson Details")
print("Name:", p.name)
print("Country:", p.country)
print("Age:", p.calculate_age())