# an exception handling in python is a 
# mechanism used to handle runtime errors so
# that the normal flow of program execution is not interrupted.

try:
    a = int(input("enter a first number: "))
    b = int(input("enter a second number: "))

    result = a/b

except ZeroDivisionError:
    print("error: division by zero is not allowed.")

else:
    print("result : ", result)

finally:
    print("program execution is completed")

# Errors 
# 1. ValueError 
# Occurs when a function recevives an invalid value

# 2. TypeError
#Occurs when an operarion is performed on an inappropriate data type

# 3. IndexError
# Occurs when accessing an invalid list index