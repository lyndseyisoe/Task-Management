from datetime import datetime


def is_valid_task(value):
    return isinstance(value, str) and len(value.strip()) > 0


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_task_title(title):
    return len(title.strip()) > 0


def validate_task_description(description):
    return len(description.strip()) > 0