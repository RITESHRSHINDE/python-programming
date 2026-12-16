# Write a python program to create “employee” collection with 
# fields” (ID, name, address, phone, email and dept) in mongoDB. 
# Perform the following operations. 
# ● Display all employees in “Accounts” department 
# ● Delete employee with ID – 210345 
# ● Update phone with new phone for employee ID- 123

import pymongo

con = pymongo.MongoClient("mongodb://localhost:27017/")

db = con["company"]
col = db["employee"]

# col.insert_many([{"id":210345,"name":"Ritesh","phone":1234567890,"email":"abc123@gmail.com","department":"management"},
#                  {"id":123,"name":"shubham","phone":1234512345,"email":"xyz1@gmail.com","department":"technical"},
#                  {"id":100023,"name":"Ritesh","phone":1231234567,"email":"abc000@gmail.com","department":"CEO"},
#                  {"id":1001,"name":"abhi","phone":1234500000,"email":"def345@gmail.com","department":"accounts"},
#                  {"id":1003,"name":"k","phone":1200500000,"email":"def3534245@gmail.com","department":"accounts"},
#                  {"id":1001,"name":"abhijit","phone":1234513200,"email":"defefgfh345@gmail.com","department":"accounts"}])

# print("inserted many records")

# # -----> 1. Display all employees in “Accounts” department 

# print("all employees from accounts department")

# for i in col.find({"department":"accounts"}):
#     print(i)

# # -----> delete employee with id 210345

# col.delete_one({"id":210345})
# print("deleted record where id is 210345")

# # --------> update phone number of employee id 123

# col.update_one({"id":123},{"$set":{"phone":1123435252}})
# print("updated phone number wehre id is 123")

for record in col.find():
    print(record)

con.close()