# places.py: turns a neighborhood name into a location, using Nominatim
import requests

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
HEADERS = {"User-Agent": "Where2Eat HCDE310 (https://github.com/10210508eva-svg/HCDE310)"}

# Nicknames people use that Nominatim doesn't know
NICKNAMES = {
    "udist": "University District",
    "u district": "University District",
    "the ave": "University District",
    "cap hill": "Capitol Hill",
    "slu": "South Lake Union",
}


def find_location(neighborhood):
    """Takes a neighborhood like "University District".
    Returns {"name", "lat", "lon"}, or None if it isn't found or Nominatim fails."""

    # 1. Swap a nickname for the real name ("Udist" -> "University District")
    search = NICKNAMES.get(neighborhood.lower(), neighborhood)

    # 2. Ask Nominatim, always inside Seattle
    try:
        r = requests.get(
            NOMINATIM_URL,
            params={"q": search + ", Seattle", "format": "json", "limit": 1},
            headers=HEADERS,
            timeout=10,
        )
    except requests.RequestException:
        print("Nominatim error: no answer")
        return None

    if r.status_code != 200:
        print("Nominatim error:", r.status_code)
        return None

    # 3. Nothing found
    results = r.json()
    if len(results) == 0:
        return None

    # 4. Keep only what we need
    place = results[0]
    return {
        "name": place["name"],              # the clean name, e.g. "University District"
        "lat": float(place["lat"]),
        "lon": float(place["lon"]),
    }