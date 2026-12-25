string ="ritesh"

result = ""


for i in range(0,len(string)-1, 2):
    result = result + string[i+1] + string[i]
print(result)
if len(string) % 2 != 0:
    result += string[-1]

print("after swap odd - even :",result)