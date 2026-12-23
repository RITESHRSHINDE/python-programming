# delegation is a feature in oop in python that can allow a method to transfer a task 
# instead of doing itself, Uses in resuable code to perform tasks

class task:
    def printer(self,word):
        self.word = word
        print("printing.....")
        print(word)


class task2:
    def __init__(self):
        self.anything = task()

    def writting(self,word):
        self.anything.printer(word)

t = task2()
t.writting("Ritesh")
        