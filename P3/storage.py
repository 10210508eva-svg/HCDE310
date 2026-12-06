# storage.py: loads and saves all groups in groups.json
# Pattern from Class 15: load -> change -> save
import json
import os

# groups.json lives in the same folder as this file
GROUPS_FILE = os.path.join(os.path.dirname(__file__), "groups.json")


def load_groups():
    """Returns a dictionary of all groups. Empty {} if the file doesn't exist yet,
    or if it is empty or broken (so one bad file doesn't crash every page)."""
    if not os.path.exists(GROUPS_FILE):
        return {}
    try:
        with open(GROUPS_FILE) as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("groups.json is empty or broken, starting with no groups")
        return {}


def save_groups(groups):
    """Takes the dictionary of all groups and writes it to groups.json.
    We write to a temporary file first, then swap it in, so the file is never half-written
    while someone else's page is reading it."""
    temp_file = GROUPS_FILE + ".tmp"
    with open(temp_file, "w") as f:
        json.dump(groups, f, indent=2)
    os.replace(temp_file, GROUPS_FILE)
