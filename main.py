from deposit import deposit
from withdrawl import withdraw
from disp_balance import display_balance
import record

def atm():
    while True:
        print("\n--- ATM System ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Display Balance")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            deposit()

        elif choice == "2":
            withdraw()

        elif choice == "3":
            display_balance()

        elif choice == "4":
            print("\n--- Transaction History ---")
            for item in record.history:
                print(item)
            if not record.history:
                print("No transactions yet.")

        elif choice == "5":
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid choice!")

atm()