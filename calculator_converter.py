def calculator():
    while True:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            print("\n1. Addition (+)")
            print("2. Subtraction (-)")
            print("3. Multiplication (*)")
            print("4. Division (/)")

            choice = input("Choose operation (1-4): ")

            if choice == "1":
                print("Result:", num1 + num2)
            elif choice == "2":
                print("Result:", num1 - num2)
            elif choice == "3":
                print("Result:", num1 * num2)
            elif choice == "4":
                if num2 != 0:
                    print("Result:", num1 / num2)
                else:
                    print("Error: Cannot divide by zero!")
            else:
                print("Invalid choice!")

            break

        except ValueError:
            print("Invalid input! Please enter numbers.")


def unit_converter():
    while True:
        print("\n--- Unit Converter ---")
        print("1. Kilometers to Miles")
        print("2. Miles to Kilometers")
        print("3. Celsius to Fahrenheit")
        print("4. Fahrenheit to Celsius")

        choice = input("Choose conversion (1-4): ")

        try:
            value = float(input("Enter value: "))

            if choice == "1":
                print("Miles:", value * 0.621371)
            elif choice == "2":
                print("Kilometers:", value / 0.621371)
            elif choice == "3":
                print("Fahrenheit:", (value * 9/5) + 32)
            elif choice == "4":
                print("Celsius:", (value - 32) * 5/9)
            else:
                print("Invalid choice!")

            break

        except ValueError:
            print("Invalid input! Enter a valid number.")


while True:
    print("\n===== INTERACTIVE CALCULATOR =====")
    print("1. Basic Calculator")
    print("2. Unit Converter")
    print("3. Exit")

    main_choice = input("Enter your choice: ")

    if main_choice == "1":
        calculator()
    elif main_choice == "2":
        unit_converter()
    elif main_choice == "3":
        print("Thank you for using the program!")
        break
    else:
        print("Invalid choice! Try again.")