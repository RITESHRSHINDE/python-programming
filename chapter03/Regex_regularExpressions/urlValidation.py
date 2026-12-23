import re

def url_validate(url):

    pattern = r'^https?://[a-zA-Z0-9]+\.[a-zA-Z0-9]{2,}$'

    if re.match(pattern,url):
        print("Valid Url")

    else:
        print("!!!! Invalid Url")

url = input("enter url for validation : ")

url_validate(url)