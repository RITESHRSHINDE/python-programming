# Write a python function to check whether giver number is prime 
#or not..

def check(n: int)-> bool:

    if n <= 1:
        return False
    i=2
    while i *i <= n:
      if n % 2 == 0:
        return False
      i += 1
    return True

print(check(11))

