dict1 = {
    "rollno1": 101, 
    "name1": "shubham"
    }
dict2 = {
    "rollno2": 102,
    "name2": "rahul"
    }

dict3 = dict1.copy()
dict3.update(dict2)

print("Merged Dictionary:", dict3)