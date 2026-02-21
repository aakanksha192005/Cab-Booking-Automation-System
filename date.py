from datetime import datetime, timedelta

def validate_date():
    while True:
        booking_date = input("Bot: Enter booking date (YYYY-MM-DD): ").strip()
        try:
            date = datetime.strptime(booking_date, "%Y-%m-%d").date()
            today = datetime.today().date()
            max_date = today + timedelta(days=15)

            if date < today:
                print("Bot: Date cannot be in the past. Please enter a valid date.")
            elif date > max_date:
                print("Bot: You can only book up to 15 days from today.")
            else:
                return booking_date
        except ValueError:
            print("Bot: Invalid date. Please enter correct date in YYYY-MM-DD format.")
