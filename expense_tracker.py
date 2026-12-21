def main():
    print("---EXPENSE TRACKER---")

    # Get user input for expense
    get_user_expense()
    # Write their expense to a file
    write_user_expense()
    # Read file and summarize expenses
    read_user_expense()
    

def get_user_expense():
    print("---GETTING USER EXPENSE---")

    expense_name = input("Enter expense name: ")
    print(f"You have entered {expense_name}\n") 

    expense_amount = float(input("Enter amount: "))
    print(f"You have enterd {expense_amount}\n")


def write_user_expense():
    print("---WRITING USER EXPENSE---")

def read_user_expense():
    print("---READING USER EXPENSE---")

if __name__ == "__main__":
    main()
