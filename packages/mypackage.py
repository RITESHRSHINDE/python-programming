# from module function/multiple functions import

from modules import add,sub,mul,div,avg


print(add(23,14))
print(sub(23,14))
print(mul(23,14))
print(div(23,14))
print(avg(23,14,4,6))

print('----------------------------------->')

#  Built in pyhton module // import module
import math
from math import pow,factorial

print(pow(2, 3)," <---power of a number")
print(factorial(6))
print(math.sqrt(25))
print(math.pi)

# import modules as m   /-----> import using alise
import math as m

print(m.sqrt(49))
