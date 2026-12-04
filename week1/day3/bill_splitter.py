bill_amount = float(input("Total bill amount? "))
no_of_people = int(input("total number of people? "))
tip_percentage = float(input("Tip percentage? "))
tip_amount = (tip_percentage/100) * (bill_amount)
grand_total = bill_amount + tip_amount
print(f"Tip amount:₹{tip_amount:.2f}")
print(f"Grand Total :₹{grand_total:.2f}")
print(f"Each person pays :₹{grand_total / no_of_people:.2f}")