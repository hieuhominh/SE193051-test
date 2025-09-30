"""A supermarket cashier scans the prices of items in a shopping cart. Write a program that uses a for loop to calculate the total bill.
Requirement: The cashier enters the prices of n items. The program should display the total amount.
"""

n = int(input("Enter the number of items:"))

total = 0

for price in range(n):
    price = float(input(f"Enter price of item {price + 1}:"))
    total += price

print(f"Total amount: {total:.2f}")