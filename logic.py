import data as data

def check_balance():
    print("\n💰 Current Balance:", data.balance)

def deposit(amount):
    if amount <= 0:
        print("❌ Invalid amount")
        return
    
    data.balance += amount
    data.transactions.append(f"Deposited ₹{amount}")
    print("✅ Amount deposited successfully")

def withdraw(amount):
    if amount <= 0:
        print("❌ Invalid amount")
        return

    if amount <= data.balance:
        data.balance -= amount
        data.transactions.append(f"Withdrew ₹{amount}")
        print("✅ Please collect your cash")
    else:
        print("❌ Insufficient balance")

def show_statement():
    print("\n📄 Transaction History:")
    if len(data.transactions) == 0:
        print("No transactions yet")
    else:
        for t in data.transactions:
            print("-", t)