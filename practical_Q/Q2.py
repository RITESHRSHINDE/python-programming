
def sum_of_squares(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i * i
    return total


num = int(input("Enter a number: "))

if num < 1:
    print("Please enter a positive natural number.")
else:
    result = sum_of_squares(num)
    print("Sum of squares of first", num, "natural numbers is:", result)
