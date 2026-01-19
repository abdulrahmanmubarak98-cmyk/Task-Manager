# creating a to-do list application
Tasks = ["apple", "banana", "mango", "pawpaw"]
# infinite loop
while True:
    print("1. Add tasks")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

# user input
    choice = input("Enter choice (1/2/3/4/): ")
# conditional statements
    if choice == "1":
        task = input("Add task: ")
        Tasks.append(task)
        print("Tasks added.")

    elif choice == "2":
        print(Tasks)

    elif choice == "3":
            task = input("Remove tasks: ")
            if task in Tasks:
             Tasks.remove(task)
             print("Task removed.")
            else:
                print("Task not found.")
# exit condition
    elif choice == "4":
        print("goodbye")
        break
    # invalid choice. protecting against invalid inputs
    else:
        print("invalid choice. Try again")

