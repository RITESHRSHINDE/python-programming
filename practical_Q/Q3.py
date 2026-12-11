
def average():
    n = int(input("How many numbers do you want to enter? "))
    
    total = 0
    
    for i in range(n):
        num = float(input("Enter a number: "))
        total = total + num
    
    avg = total / n
    return avg


result = average()
print("Average of numbers is:", result)
