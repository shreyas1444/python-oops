class bank:
    def __init__(self,ac_no,bal):
        self.ac_no = ac_no
        self.bal = bal
    def deposit(self,amount):
        self.bal = bal+amount
        print("balance=",self.bal)

ac_no = 1000
bal = 2000
amount = 3000

b1 = bank(ac_no,bal)
b1.deposit(amount)