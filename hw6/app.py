from flask import Flask, render_template, request
from places import find_location
from restaurants import find_nearby
import uuid
from flask import Flask, render_template, request, redirect
from storage import load_groups, save_groups

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/create", methods=["POST"])
def create():
    group_name = request.form.get("group_name", "").strip()
    neighborhood = request.form.get("neighborhood", "").strip()

    if group_name == "" or neighborhood == "":
        return render_template("home.html", message="Please add a group name and a neighborhood.")

    location = find_location(neighborhood)
    if location is None:
        return render_template("home.html", message=f"We couldn't find '{neighborhood}'. Check the spelling.")

    restaurants = find_nearby(location["lat"], location["lon"])
    if restaurants is None:
        return render_template("home.html", message="Couldn't load restaurants right now. Try again in a minute.")
    if len(restaurants) == 0:
        return render_template("home.html", message=f"No restaurants found near {location['name']}. Try another neighborhood.")

    # Save the new group: load -> change -> save
    group_id = uuid.uuid4().hex[:6]           # a random 6-character share code, like "k7f2a9"
    groups = load_groups()
    groups[group_id] = {
        "name": group_name,
        "neighborhood": location["name"],     # the clean name, e.g. "University District"
        "lat": location["lat"],
        "lon": location["lon"],
        "status": "joining",  
        "restaurants": restaurants,
        "members": [],
    }
    save_groups(groups)

    return redirect(f"/group/{group_id}")

@app.route("/group/<group_id>")
def group_page(group_id):
    groups = load_groups()
    group = groups.get(group_id)
    if group is None:
        return render_template("home.html", message="This group link isn't valid. Ask your friend for a new one.")

    # Build the checklist: every cuisine from the saved restaurants, each only once
    cuisines = []
    for restaurant in group["restaurants"]:
        for c in restaurant["cuisines"]:
            if c not in cuisines:
                cuisines.append(c)

    message = request.args.get("message")     # an error message from /join, if any
    return render_template("group.html", group=group, group_id=group_id,
                           cuisines=cuisines, message=message)

@app.route("/group/<group_id>/join", methods=["POST"])
def join(group_id):
    # 1. Load all groups and find this one
    groups = load_groups()
    group = groups.get(group_id)
    if group is None:
        return render_template("home.html", message="This group link isn't valid. Ask your friend for a new one.")

    # 2. Read what the friend typed and checked
    name = request.form.get("member_name", "").strip()
    picked = request.form.getlist("cuisines")      # every checked box, e.g. ["thai", "chinese"]

    # 3. Empty input? Go back to the group page with a message
    if name == "" or len(picked) == 0:
        return redirect(f"/group/{group_id}?message=Add your name and pick at least one cuisine.")

    # 4. Change and save: add the new member, then save all groups
    group["members"].append({"name": name, "cuisines": picked})
    save_groups(groups)

    # 5. Back to the group page, where the new member now shows up
    return redirect(f"/group/{group_id}")