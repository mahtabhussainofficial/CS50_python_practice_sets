
print("Welcome to the Coke Machine.")

price = 50
total = 0

while True:
    money = input("Insert Coin: ")

    if money == "25":
        total = total + 25
    elif money == "10":
        total = total + 10
    elif money == "5":
        total = total + 5

    amount_due = price - total

    if amount_due > 0:
        print("Amount Due:", amount_due)
    else:
        print("Coke!")
        print("Change Owed:", abs(amount_due))
        break
