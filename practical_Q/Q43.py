class Bank:

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def display(self):
        print("Available Balance:", self.balance)


b = Bank()

d = int(input("Enter deposit amount: "))
b.deposit(d)

w = int(input("Enter withdrawal amount: "))
b.withdraw(w)

b.display()