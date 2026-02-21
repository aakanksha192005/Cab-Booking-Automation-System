from data import load_data, get_response, match_data
from location import get_coordinates
from price import cal_distance
from save_new_data import new_data
from update_data import update_main
from cab import load_cabs, save_cabs, get_available_cabs, book_cab
from update_cab import update_cab_main
from date import validate_date
from validate_date import validate_time


def main():
    query = load_data("data.json")
    cabs_data = load_cabs()
    print("Bot: Hello, How can I help you?")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Bot: Thank you!")
            break

        tag = match_data(query, user_input)

        if tag in ["greeting", "help", "thanks", "fare_rules", "me"]:
            print("Bot:", get_response(query, tag))

        elif tag == "booking":
            print("Bot:", get_response(query, tag))
            pickup = input("Bot: Enter pickup location: ")
            drop = input("Bot: Enter drop location: ")
            
            booking_date = validate_date()
            flag = validate_time()
            while True:
                try:
                    num_passengers = int(input("Bot: Number of passengers: "))
                    if num_passengers <= 0:
                        print("Bot: Number of passengers must be at least 1.")
                    else:
                        break

                except ValueError:
                    print("Bot: Please enter a valid number.")

            pickup_coords = get_coordinates(pickup)
            drop_coords = get_coordinates(drop)

            if not pickup_coords or not drop_coords:
                print("Bot: Could not find locations.")
                continue

            distance = cal_distance(pickup_coords, drop_coords)

            available_cabs = get_available_cabs(cabs_data, pickup, drop, booking_date)

            if not available_cabs:
                print("Bot: Sorry, no cabs available")
                continue
            

            print("\n---- Booking Details ----\n")
            print("Pickup: ",pickup)
            print("Drop: ",drop)
            print("Number of passenger: ",num_passengers)
            print("Date: ",booking_date)
            


            print("\n----- Available Cabs -----\n")
            for cab in available_cabs:
                if flag:
                    estimated_fare = distance * cab["fare"] * num_passengers * 1.1 # night charge
                    print(f"Cab ID: {cab['id']}, Driver: {cab['driver']}, Rate: ₹{cab['fare']} per km per person, Night Charge:{10}% Estimated Fare: ₹{round(estimated_fare, 2)}")
                else:
                    estimated_fare = distance * cab["fare"] * num_passengers
                    print(f"Cab ID: {cab['id']}, Driver: {cab['driver']}, Rate: ₹{cab['fare']} per km per person, Estimated Fare: ₹{round(estimated_fare, 2)}")

            selected_cab_id = input("Bot: Enter the Cab ID you want to book: ").strip()

            confirm = input("Bot: Do you want to confirm this booking (yes/no): ").strip().lower()
            if confirm == "yes":
                if book_cab(cabs_data, selected_cab_id, booking_date):
                    save_cabs(cabs_data)
                    print("Bot: Booking confirmed")
                    
                else:
                    print("Bot: Could not book cab, please try again.")
            else:
                print("Bot: Booking has been cancelled")

        elif tag == "fare_inquiry":
            pickup = input("Bot: Enter pickup location: ")
            drop = input("Bot: Enter drop location: ")

            pickup_coords = get_coordinates(pickup)
            drop_coords = get_coordinates(drop)

            if not pickup_coords or not drop_coords:
                print("Bot: Could not find locations.")
                continue

            distance = cal_distance(pickup_coords, drop_coords)
            flag = validate_time()
            num_passengers = int(input("Bot: Enter number of passengers: "))

            available_cabs = get_available_cabs(cabs_data, pickup, drop, "dummy_date")

            if not available_cabs:
                print("Bot: No cabs available")
                continue

            print("\n---- Fare Details for Available Cabs ----\n")
            for cab in available_cabs:
                if flag:
                    estimated_fare = distance * cab["fare"] * num_passengers * 1.1 # night charge
                    print(f"Cab ID: {cab['id']}, Driver: {cab['driver']}, Rate: ₹{cab['fare']} per km per person, Night Charge:{10}% Estimated Fare: ₹{round(estimated_fare, 2)}")
                else:
                    estimated_fare = distance * cab["fare"] * num_passengers
                print(f"Cab ID: {cab['id']}, Driverf: {cab['driver']}, Rate: ₹{cab['fare']} per km per person, Estimated Fare: ₹{round(estimated_fare, 2)}")

        elif tag == "distance_inquiry":
            pickup = input("Bot: Enter pickup location: ")
            drop = input("Bot: Enter drop location: ")

            pickup_coords = get_coordinates(pickup)
            drop_coords = get_coordinates(drop)

            if not pickup_coords or not drop_coords:
                print("Bot: Could not find locations.")
                continue

            distance = cal_distance(pickup_coords, drop_coords)

            print("\n---- Distance Details ----\n")
            print(f"Pickup: {pickup}")
            print(f"Drop: {drop}")
            print(f"Distance: {distance} km")

        else:
            print("Bot: Sorry, I didn't understand that.")
            new_data(user_input)
            update_main()
            update_cab_main()

print("\n--- Welcome to the cab booking chatbot ---\n")
main()
