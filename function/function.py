# functions in python ///
# a block of code that performs a specific task

# syntax////

# def function_name(param1, param2..):
#  some code to perform specific task
# return value 

# function_name(arg1, arg2..)--> function call


def cal_sum(a, b):
    return a + b

sum = cal_sum(200,199)

print(sum)


# example 2

def hello():
    print("hello hiiiiii")
# function does not return aneything gives none in output

output = hello()
print(output)

# example 3

def avg_num(a, b, c):
    sum = a + b + c
    avg = sum / 3
    return avg

output = avg_num(12, 45, 67)
print(output)
