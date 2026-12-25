list1 = ["abc123", 456,56, "python789"]

list02 = [int(x) for y in list1 for x in str(y) if x.isdigit()]
list2 = [x for x in list1 if isinstance(x,int)]
print(list02,list2)