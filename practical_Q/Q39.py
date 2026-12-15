list1 = [1, 2, 3, 4, 5, 6]
list2 = [10, 11, 12, 13, 14, 15]

list3 = []

for i in list1:
    if i % 2 != 0:
        list3.append(i)

for i in list2:
    if i % 2 == 0:
        list3.append(i)

print("new list of odd even numbers", list3)