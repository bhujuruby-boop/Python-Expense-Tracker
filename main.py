
# ==================================================
#              EXPENSE TRACKER PROJECT
# ==================================================

print("Welcome to your Expense Tracker!")

# Store all expenses in a list
expenses = []


# Keep displaying the menu until the user exits
while True:

    # ---------------- MENU ----------------

    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")
    print("=====================================")

    choice = int(input("Please enter your choice: "))


    # ---------------- CHOICE 1: ADD EXPENSE ----------------

    if choice == 1:

        print("\n--- Add New Expense ---")

        date = input("Enter the date: ")
        category = input("Enter the category: ")
        description = input("Enter a short description: ")
        amount = float(input("Enter the amount: "))

        # Store one expense in a dictionary
        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        # Add the dictionary to the expenses list
        expenses.append(expense)

        print("\nExpense added successfully!")


    # ---------------- CHOICE 2: VIEW ALL EXPENSES ----------------

    elif choice == 2:

        print("\n--- All Expenses ---")

        if len(expenses) == 0:

            print("No expenses added yet!")

        else:

            count = 1

            for eachkarcha in expenses:

                print(
                    f"{count}. Date: {eachkarcha['date']} | "
                    f"Category: {eachkarcha['category']} | "
                    f"Description: {eachkarcha['description']} | "
                    f"Amount: Rs. {eachkarcha['amount']}"
                )

                count = count + 1


    # ---------------- CHOICE 3: VIEW TOTAL EXPENSE ----------------

    elif choice == 3:

        total = 0

        for eachkarcha in expenses:

            total = total + eachkarcha["amount"]

        print("\nYour total expense is: Rs.", total)


    # ---------------- CHOICE 4: EXIT ----------------

    elif choice == 4:

        print("\nThank you for using our Expense Tracker!")
        break


    # ---------------- INVALID CHOICE ----------------

    else:

        print("\nInvalid choice! Please select between 1 and 4.")


# ==================================================
#                  END OF PROJECT
# ==================================================
