from logic import *

while True:
    print("\n====== 🏧 ATM MENU ======")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Statement")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            check_balance()

        elif choice == 2:
            amount = int(input("Enter amount to deposit: "))
            deposit(amount)

        elif choice == 3:
            amount = int(input("Enter amount to withdraw: "))
            withdraw(amount)

        elif choice == 4:
            show_statement()

        elif choice == 5:
            print("👋 Thank you for using ATM")
            break

        else:
            print("❌ Invalid choice")

    except ValueError:
        print("❌ Please enter valid number")