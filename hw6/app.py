import uuid
from flask import Flask, render_template, request, redirect, jsonify

from places import find_location
from restaurants import find_nearby
from storage import load_groups, save_groups
from voting import top_cuisines, pick_options, count_votes, find_winner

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
        "status": "joining",                  # joining -> voting -> done
        "restaurants": restaurants,
        "members": [],
        "top_cuisines": [],
        "options": [],
        "votes": [],
        "winner": None,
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

    # Voting info (empty until voting starts)
    status = group.get("status", "joining")   # older groups saved before voting existed
    votes = group.get("votes", [])
    counts = count_votes(votes)
    voted = []
    for vote in votes:
        voted.append(vote["member"])

    message = request.args.get("message")     # an error message, if any
    me = request.cookies.get(f"name_{group_id}")   # who joined from this phone (None if they didn't)
    return render_template("group.html", group=group, group_id=group_id, status=status,
                           cuisines=cuisines, counts=counts, voted=voted, message=message, me=me)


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

    # 5. Back to the group page, and remember this person's name on their phone (a cookie)
    response = redirect(f"/group/{group_id}")
    response.set_cookie(f"name_{group_id}", name)
    return response


@app.route("/group/<group_id>/start", methods=["POST"])
def start(group_id):
    # Count everyone's cuisine picks, keep the top 3, pick the 5 closest matching restaurants
    groups = load_groups()
    group = groups.get(group_id)
    if group is None:
        return redirect("/")
    if len(group["members"]) == 0:
        return redirect(f"/group/{group_id}?message=At least one person needs to join before voting starts.")

    group["top_cuisines"] = top_cuisines(group["members"], group["restaurants"])
    group["options"] = pick_options(group["restaurants"], group["top_cuisines"])
    group["votes"] = []
    group["winner"] = None
    group["status"] = "voting"
    save_groups(groups)
    return redirect(f"/group/{group_id}")


@app.route("/group/<group_id>/vote", methods=["POST"])
def vote(group_id):
    groups = load_groups()
    group = groups.get(group_id)
    if group is None:
        return redirect("/")
    if group.get("status") != "voting":
        return redirect(f"/group/{group_id}?message=Voting isn't open right now.")

    name = request.form.get("member_name", "")
    restaurant_id = request.form.get("restaurant_id", "")
    if name == "" or not restaurant_id.isdigit():
        return redirect(f"/group/{group_id}?message=Pick your name and a restaurant to vote.")

    # Each person gets one vote: remove their old vote (if any), then add the new one
    new_votes = []
    for v in group["votes"]:
        if v["member"] != name:
            new_votes.append(v)
    new_votes.append({"member": name, "restaurant_id": int(restaurant_id)})  # ids are numbers in the saved data
    group["votes"] = new_votes

    # When everyone has voted, pick the winner
    if len(group["votes"]) == len(group["members"]):
        group["winner"] = find_winner(group["options"], group["votes"])
        group["status"] = "done"

    save_groups(groups)
    return redirect(f"/group/{group_id}")


@app.route("/group/<group_id>/finish", methods=["POST"])
def finish(group_id):
    # "Show the result now": in case someone never votes
    groups = load_groups()
    group = groups.get(group_id)
    if group is None:
        return redirect("/")
    if len(group.get("votes", [])) == 0:
        return redirect(f"/group/{group_id}?message=No one has voted yet.")

    group["winner"] = find_winner(group["options"], group["votes"])
    group["status"] = "done"
    save_groups(groups)
    return redirect(f"/group/{group_id}")


@app.route("/group/<group_id>/status")
def status(group_id):
    # Polling (our depth item): the page asks this every 3 seconds.
    # It returns a short "version" that changes whenever someone joins, votes, or the stage changes.
    groups = load_groups()
    group = groups.get(group_id)
    if group is None:
        return jsonify({"error": "not found"}), 404
    version = f"{group.get('status', 'joining')}-{len(group['members'])}-{len(group.get('votes', []))}"
    return jsonify({"version": version})
