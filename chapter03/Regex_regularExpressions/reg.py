import re

def mobilenumber(number):
    pattern = r'\b[6-9][0-9]{9}\b'

    if re.match(pattern,number):
        print("valid number")
    else:
        print("invalid number")

number = input("enter a number")
mobilenumber(number)