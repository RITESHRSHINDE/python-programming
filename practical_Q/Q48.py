# Write a python program to perform following operations. on 
# MongoDB Database. 
# ● Create collection “EMP” with fields: Emp-name, Emp- 
# mobile, Emp, sal, Age 
# ● Insert 5 documents. 
# ● Find the employees getting salary between 5000 to 
# 10000. 
# ● Update mobile number for the employee named as 
# “Riddhi” 
# ● Display all employees in the order of “Age” 

import pymongo

con = pymongo.MongoClient("mongodb://localhost:27017/")

db = con["COM"]
col = db["EMP"]


# #----> Insert 5 documents.
# col.insert_many([{"emp-name":"Riddhi","emp-mobile":1234567890,"emp":1001,"sal":20000,"age":21},
#                  {"emp-name":"Siddhi","emp-mobile":1234500000,"emp":1002,"sal":10000,"age":24},
#                  {"emp-name":"Sakshi","emp-mobile":1123456790,"emp":1003,"sal":4000,"age":26},
#                  {"emp-name":"Sara","emp-mobile":1238967890,"emp":1004,"sal":100000,"age":23},
#                  {"emp-name":"Sai","emp-mobile":1222567890,"emp":1005,"sal":30000,"age":21}
#                  ])
# print("insertde 5 documents")

# ## ----> find the recorde where employees getting salary in between 5000 to 10000

# for i in col.find({"sal":{"$gte":3000,"$lte":10000}}):
#     print(i)

# #--------->  Update mobile number for the employee named as “Riddhi”

# col.update_one({"emp-name":"Riddhi"},{"$set":{"emp-mobile":7517262326}})

# print("updated mobile number where employee name is 'Riddhi'")

# ----------------------> Display all employees in the order of “Age” 


print("records in order to age")
for i in col.find().sort({"age": 1}):
    print(i)




con.close()