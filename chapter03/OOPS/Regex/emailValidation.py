import re

def Email_validate(email):

    pattern = r'^[a-zA-Z0-9.%/_+-]+@[a-zA-Z0-9._/]+.[a-zA-Z0-9]{1,2}$'

    if re.match(pattern,email):
        print("valid email")
    else:
        print("invalid email")


email = input("enter your email: ")
Email_validate(email)

    