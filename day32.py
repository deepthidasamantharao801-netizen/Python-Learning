'''
Task: Built a Simple Choice Chooser:
1 -->Recursion logic Factorial
2-->sum of natural numbers(recursion)
3-->BMI calculation
4-->Fibonacci series
5-->ATM Usecase
any other number -->only enter 1-5
Q-->Quit

'''

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def sum_natural(n):
    if n == 0:
        return 0
    return n + sum_natural(n - 1)


def bmi_calculation():
    weight = float(input("Enter weight in kg: "))
    height = float(input("Enter height in meters: "))

    bmi = weight / (height * height)
    print("Your BMI is:", round(bmi, 2))


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def atm():
    balance = 10000

    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Available Balance:", balance)

        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            balance += amount
            print("Amount deposited successfully.")

        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))

            if amount <= balance:
                balance -= amount
                print("Please collect your cash.")
            else:
                print("Insufficient balance.")

        elif choice == "4":
            print("Thank you for using ATM.")
            break

        else:
            print("Invalid choice.")


while True:
    print("\n========== SIMPLE CHOICE CHOOSER ==========")
    print("1. Factorial using Recursion")
    print("2. Sum of Natural Numbers using Recursion")
    print("3. BMI Calculation")
    print("4. Fibonacci Series")
    print("5. ATM Usecase")
    print("Q. Quit")

    choice = input("\nEnter your choice: ").upper()

    if choice == "1":
        n = int(input("Enter a number: "))
        if n < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            print("Factorial:", factorial(n))

    elif choice == "2":
        n = int(input("Enter a number: "))
        if n < 0:
            print("Enter a positive number.")
        else:
            print("Sum:", sum_natural(n))

    elif choice == "3":
        bmi_calculation()

    elif choice == "4":
        n = int(input("Enter number of terms: "))
        if n <= 0:
            print("Enter a positive number.")
        else:
            print("Fibonacci Series:")
            for i in range(n):
                print(fibonacci(i), end=" ")
            print()

    elif choice == "5":
        atm()

    elif choice == "Q":
        print("Thank you! Program terminated.")
        break

    else:
        print("Please enter only 1-5 or Q.")





































































































