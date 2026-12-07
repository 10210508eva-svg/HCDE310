# check_neighborhoods.py: makes sure every neighborhood in the dropdown is found by Nominatim.
# Run from the P3 folder (needs the internet):  python3 check_neighborhoods.py
import re
import time
from location import find_location

# Read the neighborhood names from the dropdown in home.html
with open("templates/home.html") as f:
    names = re.findall(r'<option value="(.+?)">', f.read())

for name in names + ["udist", "U district", "cap hill"]:
    location = find_location(name)
    if location is None:
        print("API FAILED ", name)
    elif location == {}:
        print("NOT FOUND  ", name)
    else:
        print("ok         ", name, "->", location["name"])
    time.sleep(1)        # Nominatim asks for at most 1 request per second
