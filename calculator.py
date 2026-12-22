print("=" * 35)
print("       PYTHON CALCULATOR")
print("=" * 35)
print("Welcome! Choose an operation below.")
print()
print("Option 1 is Addition(+)")
print("Option 2 is Subtraction(-)")
print("Option 3 is Multiplication(*)")
print("Option 4 is Division(/)")
print("Option 5 is Modulus(%)")
print("Option 6 is Exponent(**)")
print("Option 7 is Division with remainder(//)")
def calculator():
    while True:
        try:
            num1 = float(input("Enter the number:"))
            num2 = float(input("Enter the number:"))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        return

    while True:
        try:
            choice = int(input("Enter the choice(1/2/3/4/5/6/7):"))
            break
        except ValueError:
            print("Invalid input. Please enter a valid choice.")
        return

    if choice == 1:
        print(f"{num1} + {num2} = {num1 + num2}")
    elif choice == 2:
        print(f"{num1} - {num2} = {num1 - num2}")
    elif choice == 3:
        print(f"{num1} * {num2} = {num1 * num2}")
    elif choice == 4:
        if num2 == 0:
            print("Cannot be divided by zero")
        else:
            print(f"{num1} / {num2} = {num1 / num2}")
    elif choice == 5:
        if num2 == 0:
            print("Cannot calculate modulus with zero")
        else:
            print(f"{num1} % {num2} = {num1 % num2}")
    elif choice == 6:
        print(f"{num1} ** {num2} = {num1 ** num2}")
    elif choice == 7:
        if num2 == 0:
            print("Cannot perform integer division by zero")
        else:
            print(f"{num1} // {num2} = {num1 // num2}")
    else:
        print("Invalid Choice")

running = True 
while running: 
    calculator()
    while True:
        answer = input("Do you want to continue? (y/n): ").lower()
        if answer == "y":
            break
        elif answer == "n":
            running = False
            break
        else:
            print("Invalid input. Please enter 'y' or 'n'.")
