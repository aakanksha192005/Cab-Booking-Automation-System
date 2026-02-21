import json
from datetime import datetime

def load_cabs(filename="cab.json"):
    with open(filename, "r") as f:
        return json.load(f)

def save_cabs(cabs_data, filename="cab.json"):
    with open(filename, "w") as f:
        json.dump(cabs_data, f, indent=4)

def reset_old_bookings(cabs_data):
    today = datetime.today().date()
    for cab in cabs_data["cabs"]:
        cab["dates_booked"] = [date for date in cab["dates_booked"] if datetime.strptime(date, "%Y-%m-%d").date() >= today]

def update_cab_main():
    cabs_data = load_cabs()
    reset_old_bookings(cabs_data)
    save_cabs(cabs_data)
    

update_cab_main()
