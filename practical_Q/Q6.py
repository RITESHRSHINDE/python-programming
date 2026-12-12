# Write a python function to check whether giver number is prime 
#or not..

def check(n: int)-> bool:

    if n <= 1:
        return False
    
    for i in range(2,n):
      if n % i == 0:
        return False
     
    return True

n = int(input("Enter a number to check if it is prime or not : "))

if check(n):
   print("yes $$ number is prime")

else:
   print("No!!!! Not prime")