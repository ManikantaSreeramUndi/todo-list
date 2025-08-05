TASKS_FILE = "tasks.txt"
tasks = []

def load_tasks():
    global tasks
    try:
        with open(TASKS_FILE, "r") as f:
            tasks = [line.strip() for line in f if line.strip()] # Read non-empty lines
    except FileNotFoundError:
        tasks = [] # No tasks yet, file doesn't exist

def save_tasks():
    with open(TASKS_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def add_task():
    task = input("Enter the task: ")
    tasks.append(task)
    save_tasks()
    print("Task added.")

def view_tasks():
    if not tasks:
        print("No tasks yet!")
        return
    print("\n--- Your Tasks ---")
    for i, task in enumerate(tasks):
        print(f"{i+1}. {task}")
    print("------------------\n")

def remove_task():
    view_tasks() # Show tasks to help user choose
    if not tasks:
        return

    try:
        task_num_str = input("Enter the number of the task to remove: ")
        task_num = int(task_num_str)
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1) # Adjust for 0-based index
            save_tasks()
            print(f"Task '{removed_task}' removed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    load_tasks()
    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            remove_task()
        elif choice == '4':
            print("Exiting To-Do List. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()