dict = {
    "name":"Ritesh",
    "mobile_no":7517262326,
    "city":"Dharashiv"
}
# # to print only keys
# print("\n-->print only keys")
# for i in dict:
#     print(i)

# # to print only values
# print("\n---> print only values")
# for i in dict.values():
#     print(i)

# # to print both keys and values
# print("\n----> prints both key and value")
# for i in dict.items():
#     print(i)


# ----------> C-U-R-D
# dict.update({"mobile_no":8379080771})
# dict["course"] = "mca"
# dict["course"] = "mba"
# dict["name"] = "Ritesh Rajabhau Shinde"
# print(dict["name"])
# print(dict.get("city"))
dict["age"] = 21
print(dict)
dict.pop("name")
dict["name"] = "Ritesh"
print(dict)
