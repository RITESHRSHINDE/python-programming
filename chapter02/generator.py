def counter(range):
    count = 1
    while count <= range:
        yield count
        count += 1

c =counter(10)

print(next(c))
print(next(c))
print(next(c))
print(next(c))
print(next(c))
print(next(c))
print(next(c))
print(next(c))
print(next(c))
