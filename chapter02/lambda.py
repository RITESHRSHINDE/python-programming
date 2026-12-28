# Using Lambda function it is easy to calculat small calculation
# lambda function is a anonymous function --> a function without a function without name 
# with only one expression and multiple parameters
#--------> Lambda function using single parameter

# Example square of number

square = lambda x:x*x
print(square(2))

#-----------> lambda function using two parameter 

# Example addition and substraction of two numbers

add = lambda a,b: a + b
print(add(23,56))

sub = lambda c,d: c-d
print(sub(100,30))

#---------------> lambda function using three argument

# example multiplication and division of three numbers

mul = lambda a,b,c: a*b*c
print(mul(1,34,6))

div = lambda d,e,f: d/e/f
print(div(23,4,50))

# ====> Lambda with built-in function 

# 1. map()
#example squre of every element of list

number = [1,2,3,4,5,6,7,8]

result = map(lambda x: x*x, number)
print(list(result))

# 2. Filter()
# example find even and Odd number

num = [1,2,3,4,5,6,7,8,9,10,11,12,13]

check = filter(lambda x: x % 2 == 0, num)
print(list(check))

check2 = filter(lambda y: y %2 != 0, num) 
print(list(check2))

# 3. sorted()
# Lambda can also help sort data according 
# to a particular codition

data = [12,34,5,1,40,2,52,7,28,2,2,4,6,100,123,24,22,87]

sort = sorted(data, key=lambda x: x, reverse=True)
print(sort)