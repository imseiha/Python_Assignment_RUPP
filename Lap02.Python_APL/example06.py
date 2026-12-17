subtotal = float(input("Please enter order amount ($): "))

if subtotal >= 20:
   delivery = 0
elif subtotal >= 10:
   delivery = 1
else:
   delivery = 2

total = subtotal + delivery

print("Order amount:", subtotal, "USD")
print("Delivery fees", delivery, "USD")
print("Total amount:", total, "USD")