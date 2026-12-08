
print("================================")
print("       SIMPLE CALCULATOR")
print("================================")

def add(a, b):
    print("\nPerforming Addition...")
    result = a + b
    print("Addition Result:", result)
    return result


def subtract(a, b):
    print("\nPerforming Subtraction...")
    result = a - b
    print("Subtraction Result:", result)
    return result
def multiply(a, b):
    print("\nPerforming Multiplication...")
    result = a * b
    print("Multiplication Result:", result)
    return result
if __name__ == "__main__":

    print("\nWelcome to the Calculator!")

    while True:
        print("\nSelect an Operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "4":
            print("\nThank you for using the calculator!")
            break

        if choice not in ["1", "2", "3"]:
            print("Invalid choice! Please try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                add(num1, num2)

            elif choice == "2":
                subtract(num1, num2)

            elif choice == "3":
                multiply(num1, num2)

        except ValueError:
            print("Please enter valid numbers!")
