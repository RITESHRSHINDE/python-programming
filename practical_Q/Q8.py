#  Q8. Write a python code to accept a string from the user and display 
#      characters present at an even index number.


string = input("Enter the string : ")

index = string[0]
word = ""
word1 =""
for index,i in enumerate(string):
    if index % 2 != 0:
         word1 = word1 + i
         
         continue
    word = word + i
print("At Even characters in string",word1)
print("At odd characters in string",word)