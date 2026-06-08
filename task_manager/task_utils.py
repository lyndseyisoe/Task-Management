from task_manager.validation import is_valid_task, validate_due_date


def add_task(tasks, title, description, due_date):

    if not is_valid_task(title) or not is_valid_task(description):
        return

    if not validate_due_date(due_date):
        return

    tasks.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    })


def mark_task_as_complete(tasks, index):

    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True


def view_pending_tasks(tasks):

    pending = [t for t in tasks if not t["completed"]]

    if len(pending) == 0:
        print("No pending tasks")
        return

    for t in pending:
        print(t["title"])


def calculate_progress(tasks):

    if len(tasks) == 0:
        return 0.0

    completed = len([t for t in tasks if t["completed"]])
    return (completed / len(tasks)) * 100