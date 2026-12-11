def validate_task_input(task_name):
    """Return True if the task name is not empty."""
    if len(task_name.strip()) > 0:
        return True
    return False
