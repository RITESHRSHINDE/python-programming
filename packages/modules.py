# Module

# A modeule is simply a python file(.py) that
#  contain function, classes, and variables.
# means modules also contains reusable block of code

# that code can include 

#  * variable 
#  * function 
#  * classes
#  * statements

#  for example   
#  when building a calculator insted of writing all calculator
#  operation in one file you can create separete modules.

#  Like inside a calculator folder 

# main.py --> contain all the reamming code except operations

# addition.py --> contains addition function/Logic code which needs just parameters 
# which is passed in main with addition function call

# substaction.py --> substraction logic

# multiplication.py --> multiplication logic 

# ------> each .py file is a saperate module.

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a/b

def avg(a, b, c, d):
    sum = a + b + c + d
    avrg = sum /4
    return avrg

# print(add(13,10))

# result = add(12,5)
# print(result)