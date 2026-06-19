class BankAccount:

    def __init__(self, name, balance):
        self.name = name          # Public variable
        self.__balance = balance  # Private variable

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid amount")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    # View balance
    def check_balance(self):
        print("Current Balance:", self.__balance)


# Creating object
user1 = BankAccount("Shoaib", 5000)

# Using methods              # Create object
user1 = BankAccount("Shoaib", 5000)

# Using methods
user1.deposit(2000)
user1.withdraw(1000)
user1.check_balance()


# Trying to access private variable directly
#print(user1.__balance)