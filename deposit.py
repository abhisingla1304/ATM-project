import record

def deposit():
    amount = input("Enter amount to deposit: ").strip()

    if not amount.isdigit():
        print("Invalid amount!")
        return

    amount = int(amount)
    record.balance += amount
    record.history.append(f"Deposited: Rs {amount}")

    print(f"Rs {amount} deposited successfully.")