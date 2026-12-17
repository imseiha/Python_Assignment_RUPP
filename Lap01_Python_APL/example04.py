EXCHANGE_RATE = 4100

amount_usd = float(input("Enter the amount in USD: "))
amount_reil = amount_usd * EXCHANGE_RATE
print(f"Total amount {amount_reil:,.2f}KHR")

amount_reil = float(input("Enter the amount in KHR: "))
amount_usd = amount_reil/EXCHANGE_RATE
print(f"Total amount {amount_usd:,.2f}USD")