
def calculator():
    print("=== Simple Calculator ===")
    while True:
        try:
            num1 = float(input("Enter first number: "))
            operator = input("Enter operator (+, -, *, /): ")
            num2 = float(input("Enter second number: "))

            if operator == '+':
                print("Result:", num1 + num2)
            elif operator == '-':
                print("Result:", num1 - num2)
            elif operator == '*':
                print("Result:", num1 * num2)
            elif operator == '/':
                if num2 == 0:
                    print("Error: Cannot divide by zero!")
                else:
                    print("Result:", num1 / num2)
            else:
                print("Invalid operator. Try again!")

            again = input("Do you want to calculate again? (y/n): ")
            if again.lower() != 'y':
                break
        except ValueError:
            print("Invalid input! Please enter numbers only.")

calculator()
