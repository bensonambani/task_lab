from task_manager.task_utils import add_task, complete_task, view_pending_tasks, show_progress
from task_manager.validation import validate_task_input


def main():
    tasks = []
    while True:
        print("\n1. Add task\n2. Complete task\n3. View pending tasks\n4. Show progress\n5. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Enter task name: ")
            if validate_task_input(name):
                add_task(tasks, name)
            else:
                print("Invalid input. Task name cannot be empty.")
        elif choice == "2":
            complete_task(tasks, input("Enter task name to complete: "))
        elif choice == "3":
            view_pending_tasks(tasks)
        elif choice == "4":
            show_progress(tasks)
        elif choice == "5":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
