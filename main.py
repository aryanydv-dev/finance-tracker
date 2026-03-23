from transactions import add_transaction, view_transactions

def menu():
    while True:
        print("\n1. Add Transaction")
        print("2. View Transactions")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            amount = float(input("Amount: "))
            category = input("Category: ")
            t_type = input("Type (income/expense): ")
            add_transaction(amount, category, t_type)
        elif choice == "2":
            view_transactions()
        elif choice == "3":
            break
menu()



