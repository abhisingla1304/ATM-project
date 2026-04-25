import record

def withdraw():
    amount = input("Enter amount to withdraw: ").strip()

    if not amount.isdigit():
        print("Invalid amount!")
        return

    amount = int(amount)

    if amount > record.balance:
        print("Insufficient balance!")
        return

    record.balance -= amount
    record.history.append(f"Withdrawn: Rs {amount}")

    print(f"Rs {amount} withdrawn successfully.")