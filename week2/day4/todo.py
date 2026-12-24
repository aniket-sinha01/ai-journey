MENU = ["1. Add task", "2. Show tasks", "3. Remove task", "4. Quit"]                                                        
def show_menu():
    for option in MENU:
        print(option)

def show_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks yet")
    else:
        for number, task in enumerate(tasks, start=1):
            print(f"{number}. {task}")

def add_task(tasks):
    task = input("Enter task: ").strip()
    if task == "":
        print("Task cannot be empty.")
    else:
        tasks.append(task)
        print(f"Added: {task}")

def remove_task(tasks):
    if len(tasks) == 0:
        print("No tasks to remove")
    else:
        try:
            task_number = int(input("Enter task number to remove: "))
        except ValueError:
            print("Invalid task number.")
            return
        if task_number > len(tasks) or task_number <= 0:
            print("Invalid task number.")
        else:
            task_removed = tasks.pop(task_number - 1)
            print(f"Removed: {task_removed}")
        
        

tasks = []
while True:
    show_menu()
    choice = input("Choose: ")
    if choice == "1":
        add_task(tasks)
    elif choice == "2":
        show_tasks(tasks)
    elif choice == "3":
        remove_task(tasks)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please choose 1-4.")
        