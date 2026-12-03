from datetime import datetime

def calculate_days_left(wedding_date):
    today = datetime.now().date()
    wedding_day = datetime.strptime(wedding_date, "%Y-%m-%d").date()
    days_left = (wedding_day - today).days
    return days_left