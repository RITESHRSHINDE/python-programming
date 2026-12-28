import re

while True:

    massage = input("enter massage(type exit to stop) : ")

    if massage.lower() =="exit":
        break

    email = re.findall(
        r'[A-Za-z0-9._%+-]+@[A-Za-z0-9]+\.[a-z]{2,}',
        massage
        )
    mobile = re.findall(
        r'\b[6-9]\d{9}\b',
        massage
    )
    print("emails", email)
    print("mobile", mobile )
    break

# output---->
# hii my name is ritesh i am mca student and currently learning 
# python my email is ritesh234@gmail.#com and my brothers emailis shailesh123@gmail.com my brother is civil engrnnerin a green design 
# #company as a designer his phone number is 8379080000 and my mo.no is 7517262300.


# emails ['ritesh234@gmail.com', 'shailesh123@gmail.com']
# mobile ['8379080000', '7517262300']
