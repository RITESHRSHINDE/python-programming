try:
    a = int(input("Enter number: "))
    b = int(input("Enter number: "))

    print("Division:", a / b)

    list = [10, 20, 30]
    index = int(input("Enter index: "))
    print(list[index])

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("Cannot divide by zero")

except IndexError:
    print("Index out of range")

except Exception as e:
    print("Error:", e)