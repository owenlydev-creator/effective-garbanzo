print("================================")
print("       MY EXPENSE TRACKER")
print("================================")

name = input("Enter your name: ")

print("Welcome", name)
income = int(input('what is your weekly income?'))
expenses = int(input('when you add you total expenses includinig the one you save what is the total amount?'))
expenses_description = input('please describe your weekly expenses in words')
balance_after_expenses = income - expenses
print(f'your total remainder is {balance_after_expenses}')
