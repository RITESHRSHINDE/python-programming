class Library:

    def read(self):
        self.acc_no = input("Enter Acc-number: ")
        self.title = input("Enter title: ")
        self.author = input("Enter author: ")
        self.publisher = input("Enter publisher: ")

    def compute(self):
        days = int(input("Enter late days: "))
        fine = days * 5
        print("Fine: Rs.", fine)

    def display(self):
        print("Acc-number:", self.acc_no)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Publisher:", self.publisher)


l = Library()

l.read()
l.display()
l.compute()