#Ruiz, Elizabeth
# Calculate the most efficient number of dollars, quarters, dimes, nickels, and pennies needed to make the given amount of money.

#get value from user
Change = float(input("Enter an amount of money: $"))
print(f"Change Amount: {Change}") 

#convert the value to an integer
Change = int(Change * 100)
print(f"Change Amount: {Change}")

#determin dollars
num_dollars = Change // 100
Change = Change - (num_dollars * 100)

num_quarters = Change // 25
Change = Change - (num_quarters * 25)

num_dimes = Change // 10
Change = Change - (num_dimes * 10)

num_nickels = Change // 5
Change = Change - (num_nickels * 5)

num_pennies = Change // 1
Change = Change - (num_pennies * 1)

if num_dollars > 0:
    if num_dollars == 1:
        print(f"{num_dollars} dollar")
    else:
            print(f"{num_dollars} dollars")

if num_quarters > 0:
    if num_quarters == 1:
        print(f"{num_quarters} quarter")
    else:
        print(f"{num_quarters} quarters")

if num_dimes > 0:
    if num_dimes == 1:
        print(f"{num_dimes} dime")
    else:
        print(f"{num_dimes} dimes")

if num_nickels > 0:
    if num_nickels == 1:
        print(f"{num_nickels} nickel")
    else:
        print(f"{num_nickels} nickels")

if num_pennies > 0:
    if num_pennies == 1:
        print(f"{num_pennies} penny")
    else:
        print(f"{num_pennies} pennies")
