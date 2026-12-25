list1 = ["ajay","vijay","ganesh",33,"35",26,36,"paresh","mahesh"]

# list2= [x[0].upper() for x in list1[0]]
# print(list2)

list2 = [x for x in list1 if isinstance(x,int)]
print(list2)

# for i in list1:
#     list1.i[0].upper()
#     print(i)

# for j in list1:
#     list2.append(j[0])

# print(list2)