from operations import add, subtract, multiply, divide


def show_menu():
    print("\n=== Modular Calculator ===")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number. Please try again.")


def format_result(value):
    if value == int(value):
        return int(value)
    return round(value, 2)


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Please select 1-5.")
            continue

        num1 = read_number("Enter first number: ")
        num2 = read_number("Enter second number: ")

        try:
            if choice == "1":
                result = add(num1, num2)
            elif choice == "2":
                result = subtract(num1, num2)
            elif choice == "3":
                result = multiply(num1, num2)
            else:
                result = divide(num1, num2)
            print(f"Result: {format_result(result)}")
        except ValueError as error:
            print("Error:", error)
main()
