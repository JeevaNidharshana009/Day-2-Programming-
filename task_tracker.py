# Student Task Tracker

def add_task():
    task = input("Enter your task: ")

    with open("tasks.txt", "a") as file:
        file.write(task + "\n")

    print("Task added successfully!")


def view_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        print("\nYour Tasks:")
        for task in tasks:
            print("-", task.strip())

    except FileNotFoundError:
        print("No tasks found!")


while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")