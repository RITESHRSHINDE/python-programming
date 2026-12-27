def fibonacci_counter(n):
    a,b = 0,1

    while a <= n:
        yield a
        a, b = b , a + b

n = int(input("enter a number for :  "))
for i in fibonacci_counter(n):
    print(i, end=" ")