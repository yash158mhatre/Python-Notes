class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited successfully.")

    def withdraw(self, cash):
        if self.balance >= cash:
            self.balance -= cash
            print(f"{cash} withdrawn successfully.")
        else:
            print("You don't have enough balance.")

    def display(self):
        print(f"Account Holder: {self.name}")
        print(f"Current Balance: ₹{self.balance}")


# Taking input and using the class
name_input = input("Enter your name: ")
account = Account(name_input, 1000)  # Starting balance is 1000

m = int(input("Press 1 for deposit and 2 for withdraw: "))

if m == 1:
    n = int(input("Enter the amount you want to add to your account: "))
    account.deposit(n)
elif m == 2:
    n = int(input("Enter the amount you want to withdraw from your account: "))
    account.withdraw(n)
else:
    print("Invalid input.")

account.display()  # Always show updated account status
