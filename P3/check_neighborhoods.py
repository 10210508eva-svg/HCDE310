# check_neighborhoods.py: finds the restaurants for EVERY neighborhood in the dropdown,
# and saves them in saved_restaurants.json.
# Why: on PythonAnywhere, Overpass often says "too many requests", so we find the
# restaurants ahead of time on our own laptop, and the app reuses the saved ones.
#
# How: we ask Overpass only ONCE, for every restaurant in Seattle (with a long wait),
# then Python picks the 20 closest for each neighborhood. 1 request instead of 32.
# Run from the P3 folder (needs the internet, takes a few minutes):  python3 check_neighborhoods.py
import time
from location import find_location, NEIGHBORHOODS
from restaurant import find_all_in_seattle, make_restaurants
from storage import save_restaurants

# 1. Overpass: every restaurant in Seattle, in one request
print("Asking Overpass for every restaurant in Seattle... (can take 1 to 3 minutes)")
places = find_all_in_seattle()
if places is None:
    print("Overpass didn't answer. Wait a few minutes and run this script again.")
    raise SystemExit
print("Got", len(places), "places from Overpass.\n")

# 2. Nominatim: where each neighborhood is, then pick its 20 closest restaurants
for name in NEIGHBORHOODS:
    location = find_location(name)
    time.sleep(1)                                      # Nominatim asks for at most 1 request per second
    if location is None:
        print("MAP SEARCH FAILED  ", name)
    elif location == {}:
        print("NOT FOUND          ", name)
    else:
        restaurants = make_restaurants(places, location["lat"], location["lon"])
        if len(restaurants) == 0:
            print("no restaurants     ", name)
        else:
            save_restaurants(name, restaurants)          # saved under the dropdown name
            print("saved              ", name, "->", len(restaurants), "restaurants")
