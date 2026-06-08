from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress
)

from task_manager.validation import is_valid_task


def main():
    tasks = []

    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if not choice.isdigit():
            print("Invalid input")
            continue

        choice = int(choice)

        if choice == 1:
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")

            if not is_valid_task(title):
                print("Invalid title")
                continue

            add_task(tasks, title, description, due_date)
            print("Task added successfully")

        elif choice == 2:
            if len(tasks) == 0:
                print("No tasks available")
                continue

            try:
                index = int(input("Enter task index: "))
                mark_task_as_complete(tasks, index)
                print("Task marked as complete")
            except ValueError:
                print("Invalid input")

        elif choice == 3:
            view_pending_tasks(tasks)

        elif choice == 4:
            progress = calculate_progress(tasks)
            print(f"Progress: {progress:.2f}%")

        elif choice == 5:
            print("Exiting program...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()