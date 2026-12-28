class ageError(Exception):
    pass

try:
    age = int(input("enter your age : "))

    if age < 18:
        raise ageError("age must be 18 or above.")

    print("eligible to vote.")

except Exception as e:
    print("Error!!!!!!!!!!!!!!!!",e)