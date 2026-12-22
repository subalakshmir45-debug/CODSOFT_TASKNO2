"""
TASK 2: SIMPLE CALCULATOR
Performs addition, subtraction, multiplication, and division.
"""

print("=" * 35)
print("          SIMPLE CALCULATOR")
print("=" * 35)

try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        result = first_number + second_number
        symbol = "+"
    elif choice == "2":
        result = first_number - second_number
        symbol = "-"
    elif choice == "3":
        result = first_number * second_number
        symbol = "*"
    elif choice == "4":
        if second_number == 0:
            print("\nError: Division by zero is not allowed.")
            raise SystemExit
        result = first_number / second_number
        symbol = "/"
    else:
        print("\nInvalid choice. Please select a number from 1 to 4.")
        raise SystemExit

    print("\n" + "-" * 35)
    print(f"Result: {first_number:g} {symbol} {second_number:g} = {result:g}")
    print("-" * 35)

except ValueError:
    print("\nInvalid input. Please enter numbers only.")
