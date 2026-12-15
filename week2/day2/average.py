count = int(input("How many numbers do you want to enter? "))

if count <= 0:
    print("No operations to perform.")
else:
    values = []
    for i in range(count):
        value = float(input(f"Enter number {i+1}: "))
        values.append(value)
    total = sum(values)    
    average = total / count
    min_number = min(values)
    max_number = max(values)
    print(f"Values: {values}")
    print(f"Total = {total:.2f}  Average = {average:.2f}  Min = {min_number:.2f}  Max = {max_number:.2f}")