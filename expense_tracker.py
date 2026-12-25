from expense import Expense

def main():
    print("---EXPENSE TRACKER---")

    # Get user input for expense
    get_user_expense()
    # Write their expense to a file
    
    # Read file and summarize expenses


def get_user_expense():
    print("---GETTING USER EXPENSE---")

    expense_name = input("Enter expense name: ")
    print(f"You have entered {expense_name}\n") 

    expense_amount = float(input("Enter amount: "))
    print(f"You have entered {expense_amount}\n")

    print(f"You have entered {expense_name} and an amount of {expense_amount}")

    expense_categories = ["FOOD", "HOME", "WORK", "FUN", "MISC"]

    # Keep repeating for a valid input
    while True:
        print("Select a category: ")
        for i, category_name in enumerate(expense_categories, start = 1):
            print(f"{i}.{category_name}")

        value_range = f"[1 - {len(expense_categories)}]"

        try:
            selected_index = int(input(f"Enter a category number {value_range}: "))

            if selected_index in range(len(expense_categories)):
                break
            else:
                print("INVALID CATEGORY, PLEASE TRY AGAIN")

        except ValueError:
            print("INVALID CATEGORY, PLEASE ENTER A NUMBER")


def write_user_expense():
    print("---WRITING USER EXPENSE---")

def read_user_expense():
    print("---READING USER EXPENSE---")

if __name__ == "__main__":
    main()
