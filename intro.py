# print("hello world")

# a = 10
# b = 20
# if a>b:
#     print("a is greater")
# else:
#     print("b is greater")

# age = int(input("enter age :")) 
# criteria_age = 20
# if  age >=  criteria_age:
#     print("you are allowed to vote")
# else:
#     print("not allowed") 

# min_bal = 2000
# balance = 8000
# with_amt = 7000
# if (balance-with_amt) > min_bal:
#     print("invalid amt")
# else:
#     balance = balance-with_amt
#     print(balance)
min_bal = 2000
balance = 8000
depo_amt = 7000
if depo_amt > min_bal:
    balance = balance + depo_amt
    print(balance)
else:
    print("invalid amount")