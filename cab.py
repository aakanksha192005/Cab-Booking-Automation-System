import json

def load_cabs(filename="cab.json"):
    with open(filename, "r") as f:
        return json.load(f)

def save_cabs(cabs_data, filename="cab.json"):
    with open(filename, "w") as f:
        json.dump(cabs_data, f, indent=4)

def get_available_cabs(cabs_data, pickup, drop, booking_date):
    available_cabs = []
    for cab in cabs_data["cabs"]:
        if (
            cab["pickup"].lower() == pickup.lower()
            and cab["drop"].lower() == drop.lower()
            and booking_date not in cab["dates_booked"]
        ):
            available_cabs.append(cab)
    return available_cabs

def book_cab(cabs_data, cab_id, booking_date):
    for cab in cabs_data["cabs"]:
        if cab["id"] == cab_id:
            cab["dates_booked"].append(booking_date)
            return True
    return False
