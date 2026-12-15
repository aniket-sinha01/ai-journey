menu = ["1. Add task", "2. Show tasks", "3. Remove task", "4. Quit"]
tasks = []
while True:
    for option in menu:
        print(f"{option}")
    choice = input("Choose: ")
    if choice == "1":
        task = input("Enter task: ")
        if task == "" or task == " ":
            print("Task cannot be empty.")
        else:
            tasks.append(task)
            print(f"Added: {task}")
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet")
        else:
            for number, item in enumerate(tasks, start=1):
                print(f"{number}. {item}")
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove")
        else:
            task_number = int(input("Enter task number to remove: "))
            if task_number > len(tasks) or task_number <= 0:
                print("Invalid task number.")
            else:
                task_removed = tasks.pop(task_number - 1)
                print(f"Removed: {task_removed}")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please choose 1-4.")
        