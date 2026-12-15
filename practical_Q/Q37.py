list1 = [10, 25, 5, 45, 30, 15]

largest = list1[0]

for i in list1:
    if i > largest:
        largest = i

print("Largest number:", largest)