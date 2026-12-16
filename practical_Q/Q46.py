# Demonstrate crud operation using python mongodb.

import pymongo

con = pymongo.MongoClient("mongodb://localhost:27017/")

db  =  con["collage"]
col = db["student"]
# # --->create
# col.insert_one({"name":"Ritesh","rollno":101,"course":"mca"})
# print("inserted one record")

# # ----> read 

# for i in col.find():
#     print(i)

# #-----> Update

# col.update_one({"name":"Ritesh"}, {"$set":{"rollno":1001}})
# print("updated one record")

# -------> delete

col.delete_one({"name":"Ritesh"})
print("deleted one record")


con.close()