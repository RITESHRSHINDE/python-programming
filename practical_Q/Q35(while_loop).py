num = int(input("Enter a number: "))

print("Factors using while loop:")

i = 1

while i <= num:
    if num % i == 0:
        print(i)

    i = i + 1