class Account:
    def __init__(self ,account_number :str , account_balance : float ,account_holder :str):
        self.account_number = account_number
        self.account_balance = account_balance
        self.account_holder = account_holder

    def deposit(self , amount):
        self.account_balance = self.account_balance + amount
    def withdraw(self , amount):
        if self.account_balance >= amount :
            self.account_balance = self.account_balance - amount
        else:
            print ('The account balance is not greater than the amount being withdrawn')    
    def check_balance(self):
        return f'Your current account balance is : {self.account_balance}'


my_account = Account('younes', 5000 , 'hh')
my_account.deposit(50000000000000000000)
my_account.check_balance()

my_account.withdraw(70000000000)
my_account.check_balance()

my_account.withdraw(70000000000000000000000000000000000000000000000)
my_account.check_balance()
