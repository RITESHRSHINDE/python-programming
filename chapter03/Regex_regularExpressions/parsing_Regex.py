import re

while True:

    massage = input("enter massage(type exit to stop) : ")

    if massage.lower() =="exit":
        break

    email = re.findall(
        r'[A-Za-z0-9._%+-]+@[A-Za-z0-9]+\.[a-z]{2,}',
        massage
        )
    print("emails", email)
    break