class BankAccount:

    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance

    #Getter method
    def get_balance (self):
        return self.__balance

    #Setter method
    def set_balance(self,amount):
        if amount >= 0 :
            self.__balance = amount
        else:
            print("Invalid amount!") 

    #Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount!")

    #withdraw method
    def withdraw(self,amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficent balance!")

#creating object
acc = BankAccount("Ali", 100000000)

print("Balance:",acc.get_balance())



acc.deposit(5000000)
acc.withdraw(3000000)


#trying to update using setter
acc.set_balance(200000000) 
print("updated Balance:",acc.get_balance())                                      