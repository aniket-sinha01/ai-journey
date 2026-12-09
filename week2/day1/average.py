count = int(input("How many numbers do you want to enter? "))

if count <= 0:
    print("No operations to perform.")
else:
    total=0.0
    for i in range(count):
        value = float(input(f"Enter number {i+1}: "))
        total += value
    
    average = total/count
    print(f"Total = {total:.2f}  Average = {average:.2f}")