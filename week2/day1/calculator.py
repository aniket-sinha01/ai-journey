while True:
    number1 = float(input("Enter first number : "))
    operator = input("Enter operator : ")
    number2 = float(input("Enter second number : "))
    is_division = operator == "/" or operator == "//" or operator == "%"
    if operator != "+" and operator != "-" and operator != "*" and operator != "/" and operator != "//" and operator != "**" and operator != "%":
        print("Unknown operator") 
    elif number2 == 0 and is_division:
        print("Error: Cannot divide by zero.")
    else:
        if operator == "+":
            result = number1 + number2
        elif operator == "-":
            result = number1 - number2
        elif operator == "*":
            result = number1 * number2
        elif operator == "/":
            result = number1 / number2
        elif operator == "//":
            result = number1 // number2
        elif operator == "%":
            result = number1 % number2
        elif operator == "**":
            result = number1 ** number2
        print(f"{number1} {operator} {number2} = {result}")
    confirmation = input("Another calculation? (yes/no): ").lower()
    if confirmation == "no":
        print("Thank you.")
        break
    elif confirmation != "yes":
        print("Invalid input. Exiting!")
        break

    