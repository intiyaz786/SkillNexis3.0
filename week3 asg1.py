class BankAccount:
    def __init__(self,name,balance=0):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print("Deposited amount: ",amount)
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print("Withdraw amount: ",amount)
        else:
            print("Insufficient Balance")
    def display_balance(self):
        print("Current Balance: ",self.balance)


account=BankAccount("Intiyaz",5000)

account.deposit(2000)
account.withdraw(1000)
account.display_balance()