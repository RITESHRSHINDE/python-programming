import re

def mobile_num_validate(number):
    pattern = r'^[6-9]\d{9}$'

    if re.match(pattern,number):
        print("valid mobile number")

    else:
        print("!!! Invalid mobile number")

number = input("enter mobile number to validate :  ")
mobile_num_validate(number)