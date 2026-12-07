# test_app.py: pytest tests for Where2Eat. Run from the P3 folder:  python3 -m pytest
# These tests use a temporary groups.json and fake API results, so they don't need the internet.
import app as where2eat
import storage
from location import clean_input
from restaurant import clean_cuisines, make_restaurants
from voting import top_cuisines, pick_options, find_winner

FAKE_LOCATION = {"name": "University District", "lat": 47.6613, "lon": -122.3132}
FAKE_RESTAURANTS = [
    {"id": 1, "name": "Panda Noodle Bar", "cuisines": ["chinese"], "address": "", "lat": 47.661, "lon": -122.313, "distance": 31},
    {"id": 2, "name": "Thai Tom", "cuisines": ["thai"], "address": "4543 University Way NE", "lat": 47.662, "lon": -122.313, "distance": 130},
    {"id": 3, "name": "Costa's", "cuisines": ["greek"], "address": "", "lat": 47.660, "lon": -122.313, "distance": 200},
    {"id": 4, "name": "Chuan House", "cuisines": ["chinese"], "address": "", "lat": 47.661, "lon": -122.313, "distance": 250},
]


def make_client(monkeypatch, tmp_path, restaurants=FAKE_RESTAURANTS, location=FAKE_LOCATION):
    """A pretend browser, with a temporary groups.json and fake API answers."""
    monkeypatch.setattr(storage, "GROUPS_FILE", str(tmp_path / "groups.json"))
    monkeypatch.setattr(storage, "SAVED_FILE", str(tmp_path / "saved_restaurants.json"))
    monkeypatch.setattr(where2eat, "find_location", lambda neighborhood: location)
    monkeypatch.setattr(where2eat, "find_nearby", lambda lat, lon: restaurants)
    return where2eat.app.test_client()


def new_group(client):
    """Creates a group and returns its page address, e.g. /group/7e5386"""
    created = client.post("/create", data={"group_name": "Friday dinner", "neighborhood": "University District"})
    share_url = created.headers["Location"]                  # /group/7e5386/share
    return share_url.replace("/share", "")


# ---------- Things going wrong ----------

def test_empty_form_shows_message(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    page = client.post("/create", data={"group_name": "", "neighborhood": ""})
    assert b"Please add a group name and a neighborhood." in page.data


def test_neighborhood_not_found(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path, location={})
    page = client.post("/create", data={"group_name": "Test", "neighborhood": "Asdfgh"})
    assert b"find &#39;Asdfgh&#39; in Seattle" in page.data


def test_nominatim_down_shows_message(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path, location=None)
    page = client.post("/create", data={"group_name": "Test", "neighborhood": "University District"})
    assert b"reach the map search right now" in page.data


def test_overpass_down_shows_message(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path, restaurants=None)
    page = client.post("/create", data={"group_name": "Test", "neighborhood": "University District"})
    assert b"load restaurants right now" in page.data


def test_reuses_saved_restaurants_when_overpass_is_down(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    new_group(client)                                        # 1st group: Overpass works, restaurants saved
    monkeypatch.setattr(where2eat, "find_nearby", lambda lat, lon: None)   # now Overpass is down
    page = client.post("/create", data={"group_name": "Second", "neighborhood": "University District"})
    assert page.status_code == 302                           # still created (sent to the share page)
    groups = storage.load_groups()
    assert len(groups) == 2
    for group in groups.values():
        assert len(group["restaurants"]) == 4               # both groups have the same 4 restaurants
    assert len(storage.load_saved_restaurants()["University District"]) == 4   # saved for next time


def test_no_restaurants_found(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path, restaurants=[])
    page = client.post("/create", data={"group_name": "Test", "neighborhood": "University District"})
    assert b"No restaurants found near University District" in page.data


def test_wrong_link_and_wrong_code(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    assert b"link isn" in client.get("/group/nope00").data
    assert b"find a group with the code" in client.get("/join?code=nope00").data


def test_same_name_cannot_join_twice(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    group_url = new_group(client)
    client.post(group_url + "/join", data={"member_name": "Eva", "cuisines": ["thai"]})
    other_phone = make_client(monkeypatch, tmp_path)            # a different friend, no cookie
    other_phone.post(group_url + "/join", data={"member_name": "eva", "cuisines": ["greek"]})
    saved = list(storage.load_groups().values())[0]
    assert len(saved["members"]) == 1


def test_broken_groups_file_does_not_crash(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    (tmp_path / "groups.json").write_text("")                   # empty file
    assert client.get("/").status_code == 200
    assert client.get("/group/abc123").status_code == 404       # "link isn't valid", not a crash


# ---------- The main flow ----------

def test_create_shows_share_page(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    created = client.post("/create", data={"group_name": "Friday dinner", "neighborhood": "Udist"})
    page = client.get(created.headers["Location"])
    assert b"Share link" in page.data
    assert b"We found 4 restaurants nearby" in page.data


def test_create_join_vote_and_winner(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    group_url = new_group(client)

    client.post(group_url + "/join", data={"member_name": "Charlene", "cuisines": ["thai"]})
    friend = make_client(monkeypatch, tmp_path)
    friend.post(group_url + "/join", data={"member_name": "Riley", "cuisines": ["thai", "chinese"]})
    client.post(group_url + "/start")
    client.post(group_url + "/vote", data={"member_name": "Charlene", "restaurant_id": "2"})
    friend.post(group_url + "/vote", data={"member_name": "Riley", "restaurant_id": "2"})

    page = client.get(group_url)
    assert b"going to Thai Tom" in page.data
    saved = list(storage.load_groups().values())[0]
    assert saved["winner"]["name"] == "Thai Tom"
    assert saved["status"] == "done"


def test_join_remembers_name(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    group_url = new_group(client)
    client.post(group_url + "/join", data={"member_name": "Charlene", "cuisines": ["thai"]})
    assert b"in, Charlene" in client.get(group_url).data           # the lobby, not the join form
    client.post(group_url + "/start")
    assert b"Voting as <strong>Charlene</strong>" in client.get(group_url).data


def test_vote_for_restaurant_not_in_options_is_rejected(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    group_url = new_group(client)
    client.post(group_url + "/join", data={"member_name": "Charlene", "cuisines": ["thai"]})
    client.post(group_url + "/start")
    client.post(group_url + "/vote", data={"member_name": "Charlene", "restaurant_id": "999"})
    saved = list(storage.load_groups().values())[0]
    assert saved["votes"] == []


def test_status_changes_when_someone_joins(monkeypatch, tmp_path):
    client = make_client(monkeypatch, tmp_path)
    group_url = new_group(client)
    before = client.get(group_url + "/status").get_json()["version"]
    client.post(group_url + "/join", data={"member_name": "Charlene", "cuisines": ["thai"]})
    after = client.get(group_url + "/status").get_json()["version"]
    assert before != after


# ---------- Helper functions (no Flask) ----------

def test_top_cuisines_and_options():
    members = [{"name": "A", "cuisines": ["thai", "chinese"]},
               {"name": "B", "cuisines": ["thai"]},
               {"name": "C", "cuisines": ["greek"]}]
    top = top_cuisines(members, FAKE_RESTAURANTS)
    assert top[0] == "thai"                                       # picked most
    options = pick_options(FAKE_RESTAURANTS, top)
    assert len(options) <= 5
    assert find_winner(options, []) is None                       # nobody voted yet


def test_cleaning_input_and_cuisines():
    assert clean_input("Udist, Seattle") == "University District"
    assert clean_cuisines("Thai;sushi;japanese;bubble_tea") == ["thai", "japanese", "bubble tea"]


def test_make_restaurants_keeps_only_close_ones():
    places = [
        {"id": 1, "lat": 47.6614, "lon": -122.3132, "tags": {"name": "Close", "cuisine": "thai"}},
        {"id": 2, "lat": 47.7000, "lon": -122.3132, "tags": {"name": "Far away", "cuisine": "thai"}},
        {"id": 3, "lat": 47.6615, "lon": -122.3132, "tags": {"cuisine": "thai"}},          # no name
    ]
    restaurants = make_restaurants(places, 47.6613, -122.3132)
    assert len(restaurants) == 1
    assert restaurants[0]["name"] == "Close"
