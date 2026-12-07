# location.py: turns a Seattle neighborhood name into a location, using Nominatim
import requests

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
HEADERS = {"User-Agent": "Where2Eat HCDE310 (https://github.com/10210508eva-svg/HCDE310)"}

# The neighborhoods in the dropdown on the home page.
# We left out neighborhoods where check_neighborhoods.py found fewer than 5 restaurants
# (Ballard, Green Lake, Magnolia...): Nominatim gives the middle of the neighborhood,
# and there it's mostly houses (or the lake), so 500 m finds almost nothing.
NEIGHBORHOODS = [
    "Beacon Hill", "Belltown", "Capitol Hill", "Central District",
    "Chinatown-International District", "Columbia City", "Downtown", "Eastlake",
    "First Hill", "Fremont", "Greenwood", "Lake City", "Madison Park",
    "Phinney Ridge", "Pioneer Square", "Queen Anne", "Ravenna", "Roosevelt",
    "South Lake Union", "University District", "Wallingford", "West Seattle",
]

# Nicknames people use that Nominatim doesn't know
NICKNAMES = {
    "udist": "University District",
    "u district": "University District",
    "u-district": "University District",
    "u_district": "University District",
    "the ave": "University District",
    "cap hill": "Capitol Hill",
    "slu": "South Lake Union",
    "id": "Chinatown-International District",
    "chinatown": "Chinatown-International District",
}


def clean_input(neighborhood):
    """Takes what the user typed, like "  Udist, Seattle ".
    Returns the name to search for, like "University District"."""
    text = neighborhood.strip()

    # People might type "University District, Seattle". We add Seattle ourselves, so remove it.
    if text.lower().endswith(", seattle"):
        text = text[:-len(", seattle")]
    elif text.lower().endswith(" seattle"):
        text = text[:-len(" seattle")]

    # Swap a nickname for the real name ("Udist" -> "University District")
    return NICKNAMES.get(text.lower(), text)


def find_location(neighborhood):
    """Takes a neighborhood like "University District".
    Returns {"name", "lat", "lon"},
    {} (an empty dictionary) if Nominatim found nothing,
    or None if Nominatim failed (down, busy, or blocked)."""
    search = clean_input(neighborhood)

    # Ask Nominatim, always inside Seattle (so "Capitol Hill" doesn't find Washington, DC)
    try:
        r = requests.get(
            NOMINATIM_URL,
            params={"q": search + ", Seattle, WA", "format": "json", "limit": 1},
            headers=HEADERS,
            timeout=10,
        )
        if r.status_code != 200:
            print("Nominatim error:", r.status_code)
            return None
        results = r.json()               # inside the try: an answer that isn't JSON won't crash the app
    except (requests.RequestException, ValueError):
        print("Nominatim error: no answer, or the answer wasn't JSON")
        return None

    # Nothing found: the spelling is probably wrong
    if len(results) == 0:
        return {}

    # Keep only what we need
    place = results[0]
    return {
        "name": place.get("name") or search,      # the clean name, e.g. "University District"
        "lat": float(place["lat"]),
        "lon": float(place["lon"]),
    }
