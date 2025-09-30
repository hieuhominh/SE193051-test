"""A person buys bus tickets until they run out of money. Each ticket costs 15 VND.
Requirement: Start with an initial balance. Use a while loop to simulate buying tickets until balance is insufficient. Display how many tickets were bought and the remaining balance.
"""


balance = float(input("Enter your initial balance (VND): "))
ticket_price = 15
tickets_bought = 0

while balance >= ticket_price:
    balance -= ticket_price
    tickets_bought += 1

print(f"Tickets bought: {tickets_bought}")
print(f"Remaining balance: {balance:.2f} VND")
