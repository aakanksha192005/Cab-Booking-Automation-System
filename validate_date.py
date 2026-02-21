from datetime import datetime

def validate_time():
    while True:
        pickup_time_str = input("Bot: Enter pickup time (HH:MM in 24-hour format): ").strip()
        try:
            pickup_time = datetime.strptime(pickup_time_str, "%H:%M").time()
            if pickup_time >= datetime.strptime("21:00", "%H:%M").time() or pickup_time < datetime.strptime("06:00", "%H:%M").time():
                return True
            else:
                return False
        except ValueError:
            print("Bot: Invalid time format. Please enter as HH:MM")
