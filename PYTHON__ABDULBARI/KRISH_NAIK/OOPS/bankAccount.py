class BankAccount:
    def __init__(self,user,balance = 0):
        self.user = user
        self.balance = balance

    def deposit(self, amount):        # deposit means adding money in what bank accounts ==> balance = 0, now zero add or deposit some money
        self.balance = self.balance + amount
        print(f'{amount} is added to zero balance. new Balance {self.balance}')

    def withdraw(self, amount): # withdrawing what = amount or money
        # check first is enough money in the bank or not
        if amount > self.balance:
            print(f"{amount} is more than amount in account so, Insufficient balance in account : {self.balance}")

        else: # after withdraw left money in the account is...
            self.balance = self.balance - amount
            print(f'{amount} is withdrawn and left balance : {self.balance}')

    def get_balance(self):
        return self.balance

user1 = BankAccount('himanshu', 10000)
print(user1.balance)

user1.deposit(1450)
#print(user1.balance)

user1.withdraw(4524)

