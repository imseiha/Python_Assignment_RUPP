daily_saving = 2000
total_saving = 0

for day in range(1,6):
    total_saving +=daily_saving
    print("Day", day, "Total:", total_saving, "KHR")
print("Final saving is:", total_saving, "KHR")