# restaurant.py: finds the restaurants near a location, using Overpass (OpenStreetMap)
import math
import requests

HEADERS = {"User-Agent": "Where2Eat HCDE310 (https://github.com/10210508eva-svg/HCDE310)"}
SERVERS = [
    "https://overpass-api.de/api/interpreter",
    "https://lz4.overpass-api.de/api/interpreter",        # backup copies of the same API
    "https://z.overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
]
WAIT = 15           # seconds to wait for each server before trying the next one
RADIUS = 500        # meters around the neighborhood
KEEP = 20           # how many of the nearest restaurants we keep

# OpenStreetMap cuisine tags overlap ("sushi" and "japanese"), which splits the group's picks.
# We merge the most common ones so each cuisine shows up once.
SAME_AS = {
    "sushi": "japanese",
    "ramen": "japanese",
    "udon": "japanese",
    "pho": "vietnamese",
    "dim sum": "chinese",
    "dumpling": "chinese",
    "taco": "mexican",
    "tacos": "mexican",
    "burrito": "mexican",
    "hamburger": "burger",
}


def ask_overpass(query, wait=WAIT):
    """Sends the query to each server until one answers. Returns the JSON, or None if all fail.
    wait: how many seconds to wait for each server."""
    for server in SERVERS:
        try:
            r = requests.post(server, data={"data": query}, headers=HEADERS, timeout=wait)
            if r.status_code == 200:
                return r.json()
            print("Overpass error from", server, ":", r.status_code)
        except (requests.RequestException, ValueError):
            print("No answer from", server)
    return None


def distance_m(lat1, lon1, lat2, lon2):
    """Roughly how many meters apart two points are (close enough for a few blocks)."""
    dy = (lat2 - lat1) * 111000
    dx = (lon2 - lon1) * 111000 * math.cos(math.radians(lat1))
    return round(math.sqrt(dx * dx + dy * dy))


def clean_cuisines(tag):
    """Takes a cuisine tag like "Thai;sushi;bubble_tea".
    Returns a clean list with no repeats, like ["thai", "japanese", "bubble tea"]."""
    cuisines = []
    for c in tag.split(";"):
        c = c.strip().lower().replace("_", " ")
        c = SAME_AS.get(c, c)
        if c != "" and c not in cuisines:
            cuisines.append(c)
    return cuisines


def by_distance(restaurant):
    """Used for sorting: sort restaurants by their distance."""
    return restaurant["distance"]


def find_nearby(lat, lon):
    """Takes a location. Returns a list of the 20 nearest restaurants (closest first),
    an empty list if there are none, or None if Overpass fails."""
    query = f"""
    [out:json][timeout:15];
    (
      node["amenity"="restaurant"]["cuisine"](around:{RADIUS},{lat},{lon});
      way["amenity"="restaurant"]["cuisine"](around:{RADIUS},{lat},{lon});
    );
    out center;
    """
    data = ask_overpass(query)
    if data is None:
        return None
    return make_restaurants(data.get("elements", []), lat, lon)


def find_all_in_seattle():
    """Asks Overpass ONCE for every restaurant in Seattle (used by check_neighborhoods.py).
    Returns the raw list of places, or None if Overpass fails. Can take a minute or two."""
    south, west, north, east = 47.49, -122.44, 47.74, -122.23     # a box around Seattle
    query = f"""
    [out:json][timeout:180];
    (
      node["amenity"="restaurant"]["cuisine"]({south},{west},{north},{east});
      way["amenity"="restaurant"]["cuisine"]({south},{west},{north},{east});
    );
    out center;
    """
    data = ask_overpass(query, wait=200)
    if data is None:
        return None
    return data.get("elements", [])


def make_restaurants(places, lat, lon):
    """Takes the places Overpass sent back and a location.
    Returns the 20 nearest restaurants within 500 m, closest first (or an empty list)."""
    restaurants = []
    for place in places:
        tags = place.get("tags", {})
        name = tags.get("name")
        if not name:                          # skip places with no name
            continue

        # a "node" has lat/lon itself; a "way" (a building outline) has them inside "center"
        r_lat = place.get("lat") or place.get("center", {}).get("lat")
        r_lon = place.get("lon") or place.get("center", {}).get("lon")
        if r_lat is None or r_lon is None:
            continue

        cuisines = clean_cuisines(tags.get("cuisine", ""))
        if len(cuisines) == 0:
            continue

        # the address comes in pieces, so join them; some restaurants don't have one
        number = tags.get("addr:housenumber", "")
        street = tags.get("addr:street", "")
        address = f"{number} {street}".strip()

        distance = distance_m(lat, lon, r_lat, r_lon)
        if distance > RADIUS:                 # too far (matters when we asked for all of Seattle)
            continue

        restaurants.append({
            "id": place["id"],
            "name": name,
            "address": address,
            "cuisines": cuisines,
            "lat": r_lat,
            "lon": r_lon,
            "distance": distance,
        })

    restaurants.sort(key=by_distance)         # closest first
    return restaurants[:KEEP]                 # keep the 20 nearest
