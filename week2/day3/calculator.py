from calculation import calculate, VALID_OPERATORS

while True:
    number1 = float(input("Enter first number : "))
    operator = input("Enter operator : ")
    number2 = float(input("Enter second number : "))

    result = calculate(number1, operator, number2)
    if result is None:
        # either the operator is invalid, or it's a division by zero.
        if operator not in VALID_OPERATORS:
            print("Unknown operator")
        else:
            print("Error: Cannot divide by zero.")
    else:
        print(f"{number1} {operator} {number2} = {result}")
    confirmation = input("Another calculation? (yes/no): ").lower()
    if confirmation == "no":
        print("Thank you.")
        break
    elif confirmation != "yes":
        print("Invalid input. Exiting!")
        break