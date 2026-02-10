import sqlite3
from datetime import datetime

# Database Connection
conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

# Create Tables
def create_tables():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS admin(
        admin_id INTEGER PRIMARY KEY,
        password TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS accounts(
        acc_no INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        balance REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        acc_no INTEGER,
        type TEXT,
        amount REAL,
        date TEXT
    )
    """)
    conn.commit()

# Create Default Admin
def create_admin():
    cursor.execute("SELECT * FROM admin")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO admin VALUES (1,'1234')")
        conn.commit()

# Admin Login
def login():
    print("\n=== ADMIN LOGIN ===")
    admin_id = input("Admin ID: ")
    password = input("Password: ")

    cursor.execute("""
    SELECT * FROM admin WHERE admin_id=? AND password=?
    """, (admin_id, password))

    if cursor.fetchone():
        print("Login Successful ✅")
        return True
    else:
        print("Invalid Login ❌")
        return False

# Create Account
def create_account():
    name = input("Customer Name: ")
    phone = input("Phone: ")
    balance = float(input("Opening Balance: "))

    cursor.execute("""
    INSERT INTO accounts(name, phone, balance)
    VALUES(?,?,?)
    """, (name, phone, balance))

    conn.commit()
    print("Account Created Successfully ✅")

# View Accounts
def view_accounts():
    cursor.execute("SELECT * FROM accounts")
    data = cursor.fetchall()

    if not data:
        print("No Accounts Found ❌")
        return

    print("\n--- ACCOUNT LIST ---")
    for a in data:
        print(f"Acc No:{a[0]} | {a[1]} | Phone:{a[2]} | Balance:{a[3]}")

# Deposit Money
def deposit():
    acc_no = input("Account Number: ")
    amount = float(input("Amount to Deposit: "))

    cursor.execute("UPDATE accounts SET balance = balance + ? WHERE acc_no=?", (amount, acc_no))
    cursor.execute("""
    INSERT INTO transactions(acc_no, type, amount, date)
    VALUES(?,?,?,?)
    """, (acc_no, "Deposit", amount, datetime.now()))

    conn.commit()
    print("Amount Deposited ✅")

# Withdraw Money
def withdraw():
    acc_no = input("Account Number: ")
    amount = float(input("Amount to Withdraw: "))

    cursor.execute("SELECT balance FROM accounts WHERE acc_no=?", (acc_no,))
    bal = cursor.fetchone()

    if not bal or bal[0] < amount:
        print("Insufficient Balance ❌")
        return

    cursor.execute("UPDATE accounts SET balance = balance - ? WHERE acc_no=?", (amount, acc_no))
    cursor.execute("""
    INSERT INTO transactions(acc_no, type, amount, date)
    VALUES(?,?,?,?)
    """, (acc_no, "Withdraw", amount, datetime.now()))

    conn.commit()
    print("Withdrawal Successful ✅")

# Transfer Money
def transfer():
    from_acc = input("From Account: ")
    to_acc = input("To Account: ")
    amount = float(input("Amount: "))

    cursor.execute("SELECT balance FROM accounts WHERE acc_no=?", (from_acc,))
    bal = cursor.fetchone()

    if not bal or bal[0] < amount:
        print("Transfer Failed ❌")
        return

    cursor.execute("UPDATE accounts SET balance = balance - ? WHERE acc_no=?", (amount, from_acc))
    cursor.execute("UPDATE accounts SET balance = balance + ? WHERE acc_no=?", (amount, to_acc))

    cursor.execute("""
    INSERT INTO transactions(acc_no, type, amount, date)
    VALUES(?,?,?,?)
    """, (from_acc, "Transfer Sent", amount, datetime.now()))

    cursor.execute("""
    INSERT INTO transactions(acc_no, type, amount, date)
    VALUES(?,?,?,?)
    """, (to_acc, "Transfer Received", amount, datetime.now()))

    conn.commit()
    print("Transfer Successful ✅")

# View Transactions
def view_transactions():
    acc_no = input("Account Number: ")

    cursor.execute("""
    SELECT type, amount, date FROM transactions WHERE acc_no=?
    """, (acc_no,))

    data = cursor.fetchall()

    if not data:
        print("No Transactions Found ❌")
        return

    print("\n--- TRANSACTION HISTORY ---")
    for t in data:
        print(f"{t[0]} | {t[1]} | {t[2]}")

# Menu
def menu():
    while True:
        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("1. Create Account")
        print("2. View Accounts")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Transfer Money")
        print("6. View Transactions")
        print("7. Logout")

        choice = input("Choose (1-7): ")

        if choice == "1":
            create_account()
        elif choice == "2":
            view_accounts()
        elif choice == "3":
            deposit()
        elif choice == "4":
            withdraw()
        elif choice == "5":
            transfer()
        elif choice == "6":
            view_transactions()
        elif choice == "7":
            print("Logged Out 👋")
            break
        else:
            print("Invalid Choice ❌")

# Main Program
def main():
    create_tables()
    create_admin()

    print("\n=== WELCOME TO BANK SYSTEM ===")

    if login():
        menu()

if __name__ == "__main__":
    main()
