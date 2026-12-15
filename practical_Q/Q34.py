def outer(a, b):

    def inner():
        return a + b

    result = inner()
    return result + 5

print("Result:", outer(10, 20))