import sys
from datetime import datetime


def calculate_days_left(wedding_date):
    today = datetime.now().date()
    wedding_day = datetime.strptime(wedding_date, "%Y-%m-%d").date()
    days_left = (wedding_day - today).days
    return days_left


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: timeline-calc.py YYYY-MM-DD")
    try:
        days_left = calculate_days_left(sys.argv[1])
    except ValueError:
        sys.exit(f"Error: '{sys.argv[1]}' is not a valid YYYY-MM-DD date")

    if days_left > 0:
        print(f"Days until the wedding: {days_left}")
    elif days_left == 0:
        print("The wedding is today!")
    else:
        print(f"The wedding was {-days_left} day(s) ago")


if __name__ == "__main__":
    main()
