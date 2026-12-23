set = {1,2,3,4,26,19,12,5,6,7,8,9,0}
set2 = {9,8,7,6,5,4,3,2,1,0,10}

set.add(110)
set2.discard(1)

set.pop()
set.remove(2)
print("Union---> ",set.union(set2))
print("intersection ---->",set.intersection(set2))
print("Difference ----->",set.difference(set2))
print("Symertic_Difference ----->",set.symmetric_difference(set2))


print(set)
set2.clear()
print(set2)
