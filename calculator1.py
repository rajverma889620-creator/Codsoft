def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return x / y


def modulus(x, y):
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return x % y


def power(x, y):
    return x ** y


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    menu = """
==== CALCULATOR MENU ====
1. Add        (+)
2. Subtract   (-)
3. Multiply   (*)
4. Divide     (/)
5. Modulus    (%)
6. Power      (**)
7. Exit
==========================
"""

    operations = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide),
        "5": ("%", modulus),
        "6": ("**", power),
    }

    while True:
        print(menu)
        choice = input("Choose an option (1-7): ").strip()

        if choice == "7":
            print("Goodbye!")
            break

        if choice not in operations:
            print("Invalid choice, please try again.")
            continue

        symbol, func = operations[choice]
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        try:
            result = func(num1, num2)
            print(f"\nResult: {num1} {symbol} {num2} = {result}\n")
        except ZeroDivisionError as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    main()