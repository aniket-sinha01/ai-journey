from calculation import calculate
from input_helpers import get_number

while True:
    number1 = get_number("Enter first number : ")
    operator = input("Enter operator : ")
    number2 = get_number("Enter second number : ")
    try:
        result = calculate(number1, operator, number2)
        print(f"{number1} {operator} {number2} = {result}")
    except (ValueError, ZeroDivisionError) as error:
        print(f"Error: {error}")
    confirmation = input("Another calculation? (yes/no): ").lower()
    if confirmation == "no":
        print("Thank you.")
        break
    elif confirmation != "yes":
        print("Invalid input. Exiting!")
        break
    