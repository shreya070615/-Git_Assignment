print("================================")
print("       INTERACTIVE CALCULATOR")
print("================================")

while True:
    print("\nChoose an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Square")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "6":
        print("Thank you for using the calculator!")
        break

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice. Try again.")
        continue

    try:
        num1 = float(input("Enter first number: "))

        if choice == "5":
            print("Square =", num1 ** 2)
            continue

        num2 = float(input("Enter second number: "))

        if choice == "1":
            print("Result =", num1 + num2)

        elif choice == "2":
            print("Result =", num1 - num2)

        elif choice == "3":
            print("Result =", num1 * num2)

        elif choice == "4":
            if num2 == 0:
                print("Cannot divide by zero!")
            else:
                print("Result =", num1 / num2)

    except ValueError:
        print("Please enter valid numbers!")
