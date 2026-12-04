import argparse
import csv
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

DEFAULT_TASKS = Path(__file__).resolve().parent.parent / "tasks.csv"
DONE_VALUES = {"yes", "y", "true", "x", "1", "done"}


def calculate_days_left(wedding_date):
    today = datetime.now().date()
    wedding_day = datetime.strptime(wedding_date, "%Y-%m-%d").date()
    days_left = (wedding_day - today).days
    return days_left


def load_tasks(path, wedding_day):
    """Return (open_tasks, done_count). Each open task is (due_date, name)."""
    open_tasks, done_count = [], 0
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = {"task", "days_before", "done"} - set(reader.fieldnames or [])
        if missing:
            sys.exit(f"Error: {path} is missing column(s): {', '.join(sorted(missing))}")
        for line, row in enumerate(reader, start=2):
            name = (row["task"] or "").strip()
            if not name:
                continue
            try:
                days_before = int(row["days_before"])
            except (TypeError, ValueError):
                sys.exit(f"Error: {path} line {line}: days_before must be a whole number")
            if (row["done"] or "").strip().lower() in DONE_VALUES:
                done_count += 1
            else:
                open_tasks.append((wedding_day - timedelta(days=days_before), name))
    return sorted(open_tasks), done_count


def describe(due, today):
    diff = (due - today).days
    if diff < 0:
        return f"{-diff} day(s) overdue"
    if diff == 0:
        return "due today"
    return f"due in {diff} day(s)"


def print_tasks(path, wedding_day, soon_days):
    today = date.today()
    open_tasks, done_count = load_tasks(path, wedding_day)
    overdue = [t for t in open_tasks if t[0] < today]
    soon = [t for t in open_tasks if today <= t[0] <= today + timedelta(days=soon_days)]

    print(f"\nOverdue ({len(overdue)}):")
    for due, name in overdue:
        print(f"- {name} (was due {due}, {describe(due, today)})")
    if not overdue:
        print("- Nothing overdue")

    print(f"\nDue in the next {soon_days} days ({len(soon)}):")
    for due, name in soon:
        print(f"- {name} (due {due}, {describe(due, today)})")
    if not soon:
        print("- Nothing due")

    later = len(open_tasks) - len(overdue) - len(soon)
    print(f"\n{done_count} done, {later} more later on")


def main():
    parser = argparse.ArgumentParser(description="Wedding countdown and task checklist")
    parser.add_argument("wedding_date", help="wedding date as YYYY-MM-DD")
    parser.add_argument("--tasks", action="store_true", help="also list overdue and upcoming tasks")
    parser.add_argument("--soon", type=int, default=30, help="days ahead that count as due soon (default 30)")
    parser.add_argument("--tasks-file", type=Path, default=DEFAULT_TASKS, help="checklist CSV to read")
    args = parser.parse_args()

    try:
        days_left = calculate_days_left(args.wedding_date)
    except ValueError:
        sys.exit(f"Error: '{args.wedding_date}' is not a valid YYYY-MM-DD date")

    if days_left > 0:
        print(f"Days until the wedding: {days_left}")
    elif days_left == 0:
        print("The wedding is today!")
    else:
        print(f"The wedding was {-days_left} day(s) ago")

    if args.tasks:
        if args.soon < 0:
            sys.exit("Error: --soon must be 0 or more")
        if not args.tasks_file.is_file():
            sys.exit(f"Error: checklist not found at {args.tasks_file}")
        wedding_day = datetime.strptime(args.wedding_date, "%Y-%m-%d").date()
        print_tasks(args.tasks_file, wedding_day, args.soon)


if __name__ == "__main__":
    main()
