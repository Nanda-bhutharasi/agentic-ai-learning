from datetime import datetime


def get_current_datetime():
    current_time = datetime.now()
    return current_time.strftime("%d %B %Y, %I:%M %p")
