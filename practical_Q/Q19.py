class Age(Exception):
    pass

age = int(input("Enter your age: "))

try:
    if age < 18 :
        raise Age("Age must be 18 or above")
    else:
        print("Eligible to vote")

except Age as e:
    print("invalid age :", e)