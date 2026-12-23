list = ["a",23,"b","c","d","ritesh",3,5,6,654]

# integer = [x for x in list if isinstance(x,int) ]
# char = [i for i in list if isinstance(i, str)]
digits = []
for i in list:
    if isinstance(i, int):
        digits.append(i)
print(digits)

print(list)