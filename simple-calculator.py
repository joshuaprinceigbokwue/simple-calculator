def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

def calculator():
    print("Simple Calculator")
    print("Operations: +, -, *, /")

    while True:
        try:
            num1 = float(input("\nEnter first number: "))
            operation = input("Enter operation (+, -, *, /): ").strip()
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numbers.")
            continue

        if operation == '+':
            result = add(num1, num2)
        elif operation == '-':
            result = subtract(num1, num2)
        elif operation == '*':
            result = multiply(num1, num2)
        elif operation == '/':
            result = divide(num1, num2)
        else:
            print("Invalid operation. Please enter +, -, *, or /.")
            continue

        print(f"Result: {result}")

        again = input("\nCalculate again? (yes/no): ").strip().lower()
        if again != 'yes':
            print("Exiting calculator. Goodbye!")
            break

if __name__ == "__main__":
    calculator()