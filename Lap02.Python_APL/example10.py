amount = int(input("Enter top-up amount (KHR): "))
while amount <= 0:
    print("Invalid amount...!")
    amount = int(input("Enter top-up amount again (KHR): "))
print("Accepted:", amount, "KHR")