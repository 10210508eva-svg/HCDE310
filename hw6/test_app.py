# test_app.py: pytest tests for Where2Eat. Run from the hw6 folder:  python3 -m pytest
# These tests use a temporary groups.json and fake API results, so they don't need the internet.
import app as where2eat
import storage
from voting import top_cuisines, pick_options, find_winner

FAKE_LOCATION = {"name": "University District", "lat": 47.6613, "lon": -122.3132}
FAKE_RESTAURANTS = [
    {"id": 1, "name": "Panda Noodle Bar", "cuisines": ["chinese"], "address": "", "distance": 31},
    {"id": 2, "name": "Thai Tom", "cuisines": ["thai"], "address": "4543 University Way NE", "distance": 130},
    {"id": 3, "name": "Costa's", "cuisines": ["greek"], "address": "", "distance": 200},
    {"id": 4, "name": "Chuan House", "cuisines": ["chinese"], "address": "", "distance": 250},
]


def make_client(monkeypatch, tmp_path, restaurants=FAKE_RESTAURANTS):
    """A pretend browser, with a temporary groups.json and fake API answers."""
    monkeypatch.setattr(storage, "GROUPS_FILE", str(tmp_path / "groups.json"))
    monkeypatch.setattr(where2eat, "find_location", lambda neighborhood: FAKE_LOCATION)
    monkeypatch.setattr(where2eat, "find_nearby", lambda lat, lon: restaurants)
    return where2eat.app.test_client()


def test_empty_form_shows_message(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    page = client.post("/create", data={"group_name": "", "neighborhood": ""})
    assert b"Please add a group name and a neighborhood." in page.data


def test_overpass_down_shows_message(monkeypatch, tmp_path):
    # Failure case: the restaurant API doesn't answer (find_nearby returns None)
    client = make_client(monkeypatch, tmp_path, restaurants=None)
    page = client.post("/create", data={"group_name": "Friday dinner", "neighborhood": "University District"})
    assert b"load restaurants right now" in page.data      # ("Couldn't" is turned into &#39; in HTML)


def test_create_join_vote_and_winner(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    created = client.post("/create", data={"group_name": "Friday dinner", "neighborhood": "University District"})
    group_url = created.headers["Location"]                       # e.g. /group/7e5386

    client.post(group_url + "/join", data={"member_name": "Charlene", "cuisines": ["thai"]})
    client.post(group_url + "/join", data={"member_name": "Eva", "cuisines": ["thai", "chinese"]})
    client.post(group_url + "/start")
    client.post(group_url + "/vote", data={"member_name": "Charlene", "restaurant_id": "2"})
    client.post(group_url + "/vote", data={"member_name": "Eva", "restaurant_id": "2"})

    page = client.get(group_url)
    assert b"going to Thai Tom" in page.data
    # Saved data: the winner is in groups.json
    saved = storage.load_groups()
    assert list(saved.values())[0]["winner"]["name"] == "Thai Tom"


def test_top_cuisines_and_options():
    members = [{"name": "A", "cuisines": ["thai", "chinese"]},
               {"name": "B", "cuisines": ["thai"]},
               {"name": "C", "cuisines": ["greek"]}]
    top = top_cuisines(members, FAKE_RESTAURANTS)
    assert top[0] == "thai"                                       # picked most
    options = pick_options(FAKE_RESTAURANTS, top)
    assert len(options) <= 5
    assert find_winner(options, []) is None                       # nobody voted yet


def test_join_remembers_name(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    group_url = client.post("/create", data={"group_name": "Test", "neighborhood": "udist"}).headers["Location"]
    client.post(group_url + "/join", data={"member_name": "Charlene", "cuisines": ["thai"]})
    client.post(group_url + "/start")
    page = client.get(group_url)
    assert b"Voting as <strong>Charlene</strong>" in page.data   # no "I am" dropdown needed
