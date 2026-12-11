def add_task(tasks, task_name):
    tasks.append({"name": task_name, "completed": False})
    print("Task added successfully")


def complete_task(tasks, task_name):
    for task in tasks:
        if task["name"] == task_name:
            task["completed"] = True
            print("Task marked as complete")
            return
    print("Task not found")


def view_pending_tasks(tasks):
    pending = [t for t in tasks if not t["completed"]]
    if len(pending) == 0:
        print("No pending tasks currently")
        return
    print("Pending tasks:")
    for t in pending:
        print("-", t["name"])


def show_progress(tasks):
    if len(tasks) == 0:
        print("No tasks currently")
        return
    done = sum(1 for t in tasks if t["completed"])
    print(f"Progress: {done}/{len(tasks)} tasks completed ({done / len(tasks) * 100:.0f}%)")
