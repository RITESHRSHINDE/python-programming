#creating file named data2.txt------->


# try:
#     with open("data2.txt", "x") as file:
#          file.write("hello! learning python file handling.")


#     print("file created and data saved successfully!")     

# except FileExistsError:
#      print("file exists!!!!!!!")

# ]--------------------------------------------

# writing in file data.txt--->
# --> that just overwrites the file and deletes privious content

# # file = open("data.txt","w") # delets the previous
# file = open("data.txt", "a") # append(just add the data without deleting previous)

# file.write(" \n hello i am a python student \n hello python")

# file.close()
# print("written succesfully!!")


# ----------------------------------------

# read the file 

file = open("data.txt","r+")

c = file.read()
# file.write("\n viit baramati")
print(c)