# Mini To-Do List App
todo_list = []

while True:
    print("\n--- To-Do List ---")
    print("1. Add Item")
    print("2. View Items")
    print("3. Delete Item")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        item = input("Enter item to add: ")
        todo_list.append(item)
        print(f"'{item}' added to your list!")

    elif choice == '2':
        if todo_list:
            print("\nYour To-Do List:")
            for idx, task in enumerate(todo_list, 1):
                print(f"{idx}. {task}")
        else:
            print("Your list is empty!")

    elif choice == '3':
        if todo_list:
            print("\nWhich item do you want to delete?")
            for idx, task in enumerate(todo_list, 1):
                print(f"{idx}. {task}")
            del_choice = int(input("Enter number: "))
            if 0 < del_choice <= len(todo_list):
                removed = todo_list.pop(del_choice - 1)
                print(f"'{removed}' removed from your list!")
            else:
                print("Invalid number!")
        else:
            print("Your list is empty!")

    elif choice == '4':
        print("Exiting... Bye!")
        break

    else:
        print("Invalid choice! Try again.")
