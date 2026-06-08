# Create a console - based Expence Tracker program in python that allows the user 
# to record daily expenses and view summaries like total spending.
# (Use concepts: loops, conditionals, lists, dictionaries, and basic input/output)

expenseslist = [] # Lists of expences in form of dictionaries
print(" Welcome to expense tracker: ")

while True:
    print("===== Menu ====")
    print("1. Add Expense")
    print("2. view all Expenses")
    print("3. View Total expenses")
    print("4. Exit")

    choice = float(input("Please Enter your choice: "))
    # Add Expenses
    if(choice == 1):
        date = input("Enter The Date of expenses: ")
        category = input("Enter the category of Expenses (Food, Travel, Books, etc.): ")
        description = input("Enter Short Description: ")
        amount = input("Enter The Amount: ")

        expense = {
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }

        expenseslist.append(expense)
        print("\nExpenses Added successfully")

    # View All expenses
    elif(choice == 2):
        if(len(expenseslist)==0):
            print("No Expenses Added")
        else:
            print("==== This is Your all expenses ====")
            count = 1
            for allexpenses in expenseslist:
                print(f"Expenses No. {count} --> {allexpenses['date']} ,{allexpenses['category']} ,{allexpenses['description']} ,{allexpenses['amount']}")
                count = count + 1

    # View all expenses
    elif (choice == 3):
        total = 0
        for allexpenses in expenseslist:
            total = total + float(allexpenses["amount"])

        print("\n Total expenses = ", total)

    # Exit
    elif (choice == 4):
        print("Thank Your for use our system !!")
        break
    
    else:
        print("Invalide choice. please try again")