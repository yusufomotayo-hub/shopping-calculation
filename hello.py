price = float(input("Enter the product price: "))
quantity = int(input("Enter the quantity: "))

total = price * quantity

if total >= 50000:
    discount = total * 0.10
    final_total = total - discount
    print("You qualify for a 10% discount!")
    print("Discount:", discount)
    print("Final amount:", final_total)
else:
    print("No discount available.")
    print("Final amount:", total)