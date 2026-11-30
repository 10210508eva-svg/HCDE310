# storage.py: loads and saves all groups in groups.json
# Pattern from Class 15: load -> change -> save
import json
import os

# groups.json lives in the same folder as this file
GROUPS_FILE = os.path.join(os.path.dirname(__file__), "groups.json") #the folder this file is in


def load_groups():
    """Returns a dictionary of all groups. Empty {} if the file doesn't exist yet."""
    if not os.path.exists(GROUPS_FILE):
        return {}
    with open(GROUPS_FILE) as f:
        return json.load(f)


def save_groups(groups):
    """Takes the dictionary of all groups and writes it to groups.json."""
    with open(GROUPS_FILE, "w") as f:
        json.dump(groups, f, indent=2)