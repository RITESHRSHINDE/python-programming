# function in python Types

# 1. Build-in function

# print(), len(), type(), range()
print("viit Baramati") 
print("Ritesh","Rajabhau","Shinde") #sep: str | None = " ",
print("from Dharashiv", end=" -->") # end: str | None = "\n"
print("Student of post graduation course MCA")


# Dafult parameter 

# in built in functions default parameter is a parameter with value which is 
# used if in further function parameter is absent

# example 1
def cal_prod(a=1, b=1): # values of a & b are dafult parameters

    print(a*b)
    return a * b
cal_prod(12, 56)


#  example 2

cities = ["delhi","mumbai","pune","latur","banglor","punjab"]
heros = ["thor","ironman","captain","marvel","loki","shaktiman"]


print(heros[0],end=" ")
print(cities[1], end=" ")

def print_len(list):
    print(len(list))

def print_list(list):
    for iteam in list:
        print(iteam)

print_list(heros)
print_len(cities)

print("------------------------------>")


# example 3
# Q write a function to find the factorial of n(n is the parameter)

# ---->

n = 5 
fact = 1
for i in range( 1, n+1):
    fact *= i
    print(fact)
print("------------------------------------------------")

def fact_num(n):
    facto = 1
    for i in range(1, n + 1):
        facto *= i
    # return facto
    print(facto)
        

fact_num(5)

print("-----------------------------------")


# Q write a function to convert USD to INR

def converter(Usd):
    INR = Usd * 98
    # return INR
    print("USD ",Usd," in INR is = ",INR)

converter(1)


# Q write a function to find an print a string odd or even 
# by recognizing given number

def detect(num):
    if num == 0:
         print("number ",num," is zero")
    elif num%2 == 0:
        print("given number ",num," is : Even")
    else:
        print("given number ",num," is : Odd")

       


detect(11)
detect(12)
detect(13)
detect(14)
detect(0)
