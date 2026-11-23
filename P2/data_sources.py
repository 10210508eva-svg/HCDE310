# data_sources.py: test calls for our two APIs (Section 4 of p2.md)
import requests
import json

HEADERS = {"User-Agent": "HCDE310 Group Restaurant Picker (charlsis@uw.edu)"}

# ---------- API 1: Nominatim (neighborhood -> location) ----------
r1 = requests.get(
    "https://nominatim.openstreetmap.org/search",
    params={"q": "University District, Seattle", "format": "json", "limit": 1},
    headers=HEADERS,
    timeout=10,
)
print("Nominatim URL:", r1.url)
place = r1.json()[0]
print(json.dumps({"display_name": place["display_name"], "lat": place["lat"], "lon": place["lon"]}, indent=2))

lat, lon = place["lat"], place["lon"]

# ---------- API 2: Overpass (location -> ALL restaurants within 1000 m) ----------
query = f"""
[out:json][timeout:50];
(
  node["amenity"="restaurant"]["cuisine"](around:500,{lat},{lon});
  way["amenity"="restaurant"]["cuisine"](around:500,{lat},{lon});
);
out center 20;
"""

SERVERS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",      # backup copy of the same API
    "https://overpass.private.coffee/api/interpreter",    # another backup copy
]

r2 = None
for server in SERVERS:
    try:
        r2 = requests.post(server, data={"data": query}, headers=HEADERS, timeout=60)
        if r2.status_code == 200:
            print("\nAnswered by:", server)
            break                       # it worked, stop trying
        print("Error from", server, ":", r2.status_code)
    except requests.RequestException:
        print("No answer from", server, "- trying the next one")

if r2 is None or r2.status_code != 200:
    print("All Overpass servers failed. Try again in a minute.")
    exit()

restaurants = r2.json()["elements"]
print("Restaurants found:", len(restaurants))

# Collect the cuisines that exist nearby -> these become the checkboxes
cuisines = []
for place in restaurants:
    for c in place["tags"]["cuisine"].split(";"):      # some say "thai;vietnamese"
        if c not in cuisines:
            cuisines.append(c)
print("Cuisines nearby (checkbox options):", cuisines)

print(json.dumps(restaurants[:5], indent=2))           # first 5, for p2.md