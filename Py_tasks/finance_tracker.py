import sqlite3
from datetime import date

DB_NAME = "finance.db"

def connect():
    """Open the database and make sure the table exists."""
    conn = sqlite3.connect(DB_NAME)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS Transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        type TEXT NOT NULL,
    -- 'income' or 'expense'
        category TEXT NOT NULL,
        amount REAL NOT NULL,
        description TEXT
        )  
        """
    )
    conn.commit()
    return conn

def ask_amount(prompt):
    """Ask until the user types a valid positive number."""
    while True:
        try:
            amount = float(input(prompt))
            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                return amount
        except ValueError:
            print("Please enter a valid number, e.g 250 or 90.50.")

def ask_type(prompt):
    """Ask for 'income' or 'expense'."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in ("income", "expense"):
            return choice
        print("Type either 'income' or 'expense'.")

def ask_date(prompt):
    """Ask for a date. press Enter to use today's date."""
    while True:
        text = input(prompt).strip()
        if text == "":
            return str(date.today())
        try:
            date.fromisoformat(text) # checks the format YYYY-MM-DD
            return text
        except ValueError:
            print("Use the format YYYY-MM-DD, e.g 2022-01-31.")

#------- CREATE -------
def add_transaction(conn):
    print("\n-- Add a transaction --")
    t_type = ask_type("Type (income or expense): ")
    category = input("Category: ").strip() or "General"
    amount = ask_amount("Amount: ")
    description = input("Note (optional): ").strip()
    t_date = ask_date("Enter date: ")

    conn.execute(
        "INSERT INTO transactions (date, type, category, amount, description) "
        "VALUES (?, ?, ?, ?, ?)",
        (t_date, t_type, category, amount, description),
    )
    conn.commit()
    print("Saved!")

#------- READ -------
def view_transactions(conn):
    print("\n-- All transactions --")
    rows = conn.execute("SELECT id, date, type, category, amount, description"
                        " FROM transactions ORDER BY date DESC, id DESC").fetchall()
    if not rows:
        print("No records saved.")
        return

    print(f"{'ID':<4} {'Date':<11} {'Type':<8} {'Category':<14} {'Amount':>10} Note")
    print("-" * 60)
    for r in rows:
        print(f"{r[0]:<4} {r[1]:<11} {r[2]:<8} {r[3]:<14} {r[4]:>10.2f} {r[5] or ''}")

def show_summary(conn):
    print("\n-- Summary --")
    income = conn.execute(
        "SELECT COALESCE(SUM(amount),0) FROM transactions WHERE type = 'income'").fetchone()[0]
    expense = conn.execute(
        "SELECT COALESCE(SUM(amount),0) FROM transactions WHERE type = 'expense'").fetchone()[0]

    print(f"Total income : {income:,.2f}")
    print(f"Total expense: {expense:,.2f}")
    print(f"Balance      : {income - expense:,.2f}")

    # Spending per category
    rows = conn.execute(
        "SELECT category, SUM(amount) FROM transactions "
        "WHERE type='expense' GROUP BY category ORDER BY SUM(amount) DESC"
    ).fetchall()
    if rows:
        print("\nSpending by category:")
        for category, total in rows:
            print(f"  {category:<14} {total:,.2f}")

# ---------- UPDATE ----------
def update_transaction(conn):
    view_transactions(conn)
    try:
        t_id = int(input("\nEnter the ID to edit: "))
    except ValueError:
        print("That's not a valid ID.")
        return

    row = conn.execute(
        "SELECT date, type, category, amount, description FROM transactions WHERE id=?",
        (t_id,),
    ).fetchone()
    if row is None:
        print("No record with that ID.")
        return

    print("Press Enter to keep the current value.")
    old_date, old_type, old_cat, old_amount, old_desc = row

    new_type = input(f"Type [{old_type}]: ").strip().lower() or old_type
    if new_type not in ("income", "expense"):
        print("Type must be 'income' or 'expense'. Update cancelled.")
        return

    new_cat = input(f"Category [{old_cat}]: ").strip() or old_cat

    amount_text = input(f"Amount [{old_amount}]: ").strip()
    try:
        new_amount = float(amount_text) if amount_text else old_amount
    except ValueError:
        print("Invalid amount. Update cancelled.")
        return

    new_desc = input(f"Note [{old_desc or ''}]: ").strip() or old_desc
    new_date = input(f"Date [{old_date}]: ").strip() or old_date
    try:
        date.fromisoformat(new_date)
    except ValueError:
        print("Invalid date. Update cancelled.")
        return

    conn.execute(
        "UPDATE transactions SET date=?, type=?, category=?, amount=?, description=? "
        "WHERE id=?",
        (new_date, new_type, new_cat, new_amount, new_desc, t_id),
    )
    conn.commit()
    print("Updated!")


# ---------- DELETE ----------
def delete_transaction(conn):
    view_transactions(conn)
    try:
        t_id = int(input("\nEnter the ID to delete: "))
    except ValueError:
        print("That's not a valid ID.")
        return

    confirm = input(f"Delete record {t_id}? (y/n): ").strip().lower()
    if confirm != "y":
        print("Cancelled.")
        return

    cursor = conn.execute("DELETE FROM transactions WHERE id=?", (t_id,))
    conn.commit()
    if cursor.rowcount == 0:
        print("No record with that ID.")
    else:
        print("Deleted!")


# ---------- MAIN MENU ----------
def main():
    conn = connect()

    while True:
        print("\n===== FINANCE TRACKER =====")
        print("1. Add transaction")
        print("2. View all transactions")
        print("3. Edit a transaction")
        print("4. Delete a transaction")
        print("5. Summary / balance")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_transaction(conn)
        elif choice == "2":
            view_transactions(conn)
        elif choice == "3":
            update_transaction(conn)
        elif choice == "4":
            delete_transaction(conn)
        elif choice == "5":
            show_summary(conn)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please pick a number from 1 to 6.")

    conn.close()


if __name__ == "__main__":
    main()



