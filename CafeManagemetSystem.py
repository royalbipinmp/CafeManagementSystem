# Cafe Menu
print("Welcome to the Cafe!")
print("------ MENU ------")
print("1. Coffee - $2")
print("2. Tea - $1.5")
print("3. Sandwich - $3")
print("4. Cake - $2.5")

# Prices
coffee_price = 2
tea_price = 1.5
sandwich_price = 3
cake_price = 2.5

# Ask user for input
item = input("What would you like to order? ").lower()
quantity = int(input("How many would you like? "))

# Calculate total
if item == "coffee":
    total = coffee_price * quantity
elif item == "tea":
    total = tea_price * quantity
elif item == "sandwich":
    total = sandwich_price * quantity
elif item == "cake":
    total = cake_price * quantity
else:
    print("Item not available.")
    total = 0

# Show bill
if total > 0:
    print(f"You ordered {quantity} {item}(s).")
    print(f"Total bill: ${total}")
