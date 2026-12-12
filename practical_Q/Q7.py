# Q7. Write a program that accept the string from user and display the 
#     same string after removing vowels from it.


string = input("enter your string : ")
vowels = "AEIOUaeiou"
word = ""
for i in string:
    if i  in vowels:
     continue
    word += i
print(list[word])