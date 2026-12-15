import threading
import time
import math

def square(n):
    print("Square:", n * n)

def factorial(n):
    print("Factorial:", math.factorial(n))

num = 5

start = time.time()

t1 = threading.Thread(target=square, args=(num,))
t2 = threading.Thread(target=factorial, args=(num,))

t1.start()
t2.start()

t1.join()
t2.join()

end = time.time()

print("Total execution time:", end - start, "seconds")