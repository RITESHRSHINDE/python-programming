num = int(input("Enter a number: "))

print("Prime factors are:")

i = 2

while i <= num:
    if num % i == 0:
        print(i)
        num = num // i
    else:
        i = i + 1