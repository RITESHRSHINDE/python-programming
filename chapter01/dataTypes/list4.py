sentence = ("python programming language")

words = sentence.split()

count = ""
for word in words:
   if len(word) > len(count):
      count = word
print("longest word :",count)