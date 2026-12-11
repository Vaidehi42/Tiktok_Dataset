a = input("Enter your name: ")

while True:
    try:
        n = int(input("How many items you want to buy? \n"))
        if n > 0:
            break
        print("Please enter a positive number of items.")
    except ValueError:
        print("Please enter a valid whole number.")

cart = []
totalbill = 0

for i in range(n):
    item = input("Enter the name of the item: ")

    while True:
        try:
            price = float(input("Enter the price of the item: "))
            if price >= 0:
                break
            print("Please enter a price of zero or more.")
        except ValueError:
            print("Please enter a valid price.")

    cart.append((item, price))
    totalbill += price

if totalbill >= 1000:
    discount = totalbill * 0.2
elif totalbill >= 500:
    discount = totalbill * 0.1
elif totalbill >= 200:
    discount = totalbill * 0.05
else:
    discount = 0

totalbill1 = totalbill - discount

print(f"\nReceipt\n{a}, your purchased items are:")

for item, price in cart:
    print(f"- {item}: {price:.2f} rupees")

print(f"Total bill: {totalbill:.2f} rupees")
print(f"Discount amount: {discount:.2f} rupees")
print(f"Amount to be paid: {totalbill1:.2f} rupees")
