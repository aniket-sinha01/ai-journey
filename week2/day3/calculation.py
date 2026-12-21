DIVISION_OPERATORS  = ["/", "//", "%"]
VALID_OPERATORS = ["+", "-", "*", "/", "//", "%", "**"]
def calculate(number1, operator, number2):
    is_division = operator in DIVISION_OPERATORS
    if operator not in VALID_OPERATORS:
        return None
    if number2 == 0 and is_division:
        return None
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
    return result