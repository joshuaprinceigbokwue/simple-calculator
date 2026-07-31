def calculate(num1, num2, operation):
    if operation == "add":
        return num1 + num2

    elif operation == "sub":
        return num1 - num2

    elif operation == "mul":
        return num1 * num2

    elif operation == "div":
        if num2 == 0:
            return "Cannot divide by zero"
        return num1 / num2

    return "Invalid Operation"