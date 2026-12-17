budget = 20000
lunch = 8000
coffe = 6500

remaining = budget - lunch
remaining -= coffe

print("Remaining:", remaining, "KHR")
print("Can buy a snack:", remaining >= 4000)
print("Can buy two snack:", remaining >= 8000)
print("Within budget:", remaining >= 0 and budget > 0)
print("No money left:", not bool(remaining))