try:
    x = int(input("enter a number x :  "))
    y = int(input("enter a number Y :  "))

    print("result:",x / y)

except ZeroDivisionError:
    print("zero is not divideble")

except ValueError:
    print("please enter valid value.")

except Exception:
    print("something went wrong.")