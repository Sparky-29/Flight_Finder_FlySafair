from find_flight import flight_info
import json
from utils import DateRange

print("Do you want the cheapest flight or a flight at the earliest or latest time?")

dates = DateRange().Fridays()

data = json.loads(open("config.json").read())
data["departure"] = dates

flight = flight_info(origin = data["origin"], destination = data["destination"], departure = data["departure"])

looping = True

while looping:
    
    flight_option = input("If cheapest flight enter 'cheap', if at earliest or latest enter 'time':\n ").lower()
    
    if flight_option == "cheap":
        flight.Safair()
        cheap = flight.find_cheapest_flight()
        flight.click_cheap_flight(cheap)
        break
        

    elif flight_option == "time":
        while looping:
            early_late = input("If earliest enter 'early', if latest enter 'late':\n ").lower()
            if early_late == "early" or early_late == "late":
                flight.Safair()
                flight.time_flight(early_late)
                looping = False
            else:
                print("Please enter a valid option")
    
    else:
        print("Please enter a valid option")