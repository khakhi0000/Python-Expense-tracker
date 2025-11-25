import os

file_name = "expense.txt"

def add_expense():
    name = input("Enter expense name: ")
    amount = input("Enter expense amount: ")
    with open(file_name, "a") as f:
        f.write(f" {name},{amount}\n")
        print("Added")
def view_expense():
    if not os.path.exists(file_name):
        print("No expense found\n")
        return
    print("Expense is below\n")
    with open(file_name , 'r' ) as f:
        for line in f:
            item, amount = line.strip().split(",")
            print(f"{item},{amount}")
        print()
def total_expense():
    if not os.path.exists(file_name):
        print("No expense found\n")
        return

    total = 0
    with open(file_name ,"r") as f:
        for line in f:
            _, amount = line.strip().split(",")
            total += float(amount)
    print(f"Total Expense: {total}\n")

def menu():
    while True:
        print("1: Add expense ")
        print("2: View expense ")
        print("3: Total expense ")
        print("4: Exit ")

        choice = input("Enter your choice: ")

        if choice == '1':
           add_expense()
        elif choice == "2":
           view_expense()
        elif choice == "3":
           total_expense()
        elif choice == '4':
            print("Thank you")
            break
        else:
           print("Invalid choice")

menu()






