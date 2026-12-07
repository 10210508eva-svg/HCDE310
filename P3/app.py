# app.py: the routes for Where2Eat
#
# The flow (same as our wireframe):
#   /                     home: the owner types a group name and neighborhood
#   /create               finds the location and restaurants, saves the group
#   /group/<id>/share     the share link with a Copy button
#   /group/<id>           the group page. What it shows depends on the stage:
#                           joining + you haven't joined -> join.html  (name + cuisines)
#                           joining + you joined         -> lobby.html (who's in + "Find restaurants")
#                           voting                       -> vote.html  (pick 1 of 5 restaurants)
#                           done                         -> result.html (the winner + other votes)
#   /join                 "Join with a code" for friends who got the code instead of the link
#   /group/<id>/status    the page asks this every 3 seconds (our depth item: multiplayer)
import uuid
from flask import Flask, render_template, request, redirect, jsonify

from location import find_location
from restaurant import find_nearby
from storage import load_groups, save_groups
from voting import (top_cuisines, pick_options, count_votes, find_winner,
                    cuisine_picks, ranked_options)

app = Flask(__name__)

COOKIE_DAYS = 2      # how long a phone remembers who you are in a group


def find_group(group_id):
    """Returns (all groups, this group). The group is None if the code is wrong."""
    groups = load_groups()
    return groups, groups.get(group_id.lower())


def member_names(group):
    names = []
    for member in group["members"]:
        names.append(member["name"])
    return names


def who_am_i(group, group_id):
    """Returns the name this phone joined with (saved in a cookie), or None."""
    me = request.cookies.get(f"name_{group_id}")
    if me in member_names(group):
        return me
    return None


def saved_restaurants(groups, neighborhood):
    """Looks for a group that already searched this neighborhood.
    Returns its saved restaurants, or None if no group has searched it yet."""
    for group in groups.values():
        if group["neighborhood"] == neighborhood and len(group["restaurants"]) > 0:
            return group["restaurants"]
    return None


def bad_link():
    return render_template("home.html", message="This group link isn't valid. Ask your friend for a new one."), 404


# ---------- Home and creating a group ----------

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/create", methods=["POST"])
def create():
    group_name = request.form.get("group_name", "").strip()
    neighborhood = request.form.get("neighborhood", "").strip()

    # The user made a mistake: empty fields
    if group_name == "" or neighborhood == "":
        return render_template("home.html", message="Please add a group name and a neighborhood.",
                               group_name=group_name, neighborhood=neighborhood)

    # API 1: Nominatim turns the neighborhood into a location
    location = find_location(neighborhood)
    if location is None:                  # Nominatim didn't answer
        return render_template("home.html",
                               message="Couldn't reach the map search right now. Try again in a minute.",
                               group_name=group_name, neighborhood=neighborhood)
    if location == {}:                    # Nominatim answered, but found nothing
        return render_template("home.html",
                               message=f"We couldn't find '{neighborhood}' in Seattle. Pick a neighborhood from the list.",
                               group_name=group_name, neighborhood=neighborhood)

    # API 2: Overpass finds the restaurants near that location.
    # If another group already searched this neighborhood, reuse those restaurants instead:
    # it's faster, and Overpass often says "too many requests" on PythonAnywhere.
    groups = load_groups()
    restaurants = saved_restaurants(groups, location["name"])
    if restaurants is None:
        restaurants = find_nearby(location["lat"], location["lon"])
    if restaurants is None:
        return render_template("home.html",
                               message="Couldn't load restaurants right now. Try again in a minute.",
                               group_name=group_name, neighborhood=neighborhood)
    if len(restaurants) == 0:
        return render_template("home.html",
                               message=f"No restaurants found near {location['name']}. Try another neighborhood.",
                               group_name=group_name, neighborhood=neighborhood)

    # Save the new group: load -> change -> save
    group_id = uuid.uuid4().hex[:6]           # a random 6-character share code, like "k7f2a9"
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

    return redirect(f"/group/{group_id}/share")


@app.route("/join")
def join_with_code():
    # "Already have a group? Join with a code"
    code = request.args.get("code", "").strip().lower()
    if code == "":
        return render_template("code.html")

    groups, group = find_group(code)
    if group is None:
        return render_template("code.html", code=code,
                               message=f"We couldn't find a group with the code '{code}'. Check the code and try again.")
    return redirect(f"/group/{code}")


# ---------- The group ----------

@app.route("/group/<group_id>/share")
def share(group_id):
    groups, group = find_group(group_id)
    if group is None:
        return bad_link()
    link = request.host_url + "group/" + group_id
    return render_template("share.html", group=group, group_id=group_id, link=link)


@app.route("/group/<group_id>")
def group_page(group_id):
    groups, group = find_group(group_id)
    if group is None:
        return bad_link()

    group_id = group_id.lower()
    me = who_am_i(group, group_id)
    message = request.args.get("message")         # an error message, if any
    link = request.host_url + "group/" + group_id
    status = group.get("status", "joining")

    # Stage 1: joining
    if status == "joining":
        if me is None:
            # Build the checklist: every cuisine from the saved restaurants, each only once,
            # with how many nearby restaurants serve it
            nearby = {}
            for restaurant in group["restaurants"]:
                for c in restaurant["cuisines"]:
                    nearby[c] = nearby.get(c, 0) + 1
            cuisines = sorted(nearby.items(), key=lambda item: item[1], reverse=True)
            return render_template("join.html", group=group, group_id=group_id,
                                   cuisines=cuisines, message=message)

        return render_template("lobby.html", group=group, group_id=group_id, me=me, link=link,
                               picks=cuisine_picks(group["members"]), message=message)

    # Stage 2: voting
    votes = group.get("votes", [])
    if status == "voting":
        my_vote = None
        voted = []
        for vote in votes:
            voted.append(vote["member"])
            if vote["member"] == me:
                my_vote = vote["restaurant_id"]
        return render_template("vote.html", group=group, group_id=group_id, me=me,
                               counts=count_votes(votes), voted=voted, my_vote=my_vote,
                               message=message)

    # Stage 3: done
    return render_template("result.html", group=group, group_id=group_id,
                           ranked=ranked_options(group["options"], votes))


@app.route("/group/<group_id>/join", methods=["POST"])
def join(group_id):
    # 1. Load all groups and find this one
    groups, group = find_group(group_id)
    if group is None:
        return bad_link()
    group_id = group_id.lower()

    if group["status"] != "joining":
        return redirect(f"/group/{group_id}?message=Voting already started, so you can't join this group now.")

    # 2. Read what the friend typed and checked
    name = request.form.get("member_name", "").strip()
    picked = request.form.getlist("cuisines")      # every checked box, e.g. ["thai", "chinese"]

    # 3. The user made a mistake? Go back to the group page with a message
    if name == "" or len(picked) == 0:
        return redirect(f"/group/{group_id}?message=Add your name and pick at least one cuisine.")
    if len(name) > 30:
        return redirect(f"/group/{group_id}?message=Please use a shorter name (30 letters or less).")
    for existing in member_names(group):
        if existing.lower() == name.lower():
            return redirect(f"/group/{group_id}?message=Someone named {existing} already joined. "
                            "Try adding your last initial.")

    # 4. Change and save: add the new member, then save all groups
    group["members"].append({"name": name, "cuisines": picked})
    save_groups(groups)

    # 5. Back to the group page, and remember this person's name on their phone (a cookie)
    response = redirect(f"/group/{group_id}")
    response.set_cookie(f"name_{group_id}", name, max_age=COOKIE_DAYS * 24 * 60 * 60)
    return response


@app.route("/group/<group_id>/start", methods=["POST"])
def start(group_id):
    # "Find restaurants": count everyone's cuisine picks, keep the top 3,
    # and pick the 5 closest restaurants with those cuisines
    groups, group = find_group(group_id)
    if group is None:
        return bad_link()
    group_id = group_id.lower()

    if group["status"] != "joining":
        return redirect(f"/group/{group_id}")        # someone else already started it
    if len(group["members"]) == 0:
        return redirect(f"/group/{group_id}?message=At least one person needs to join before you find restaurants.")

    group["top_cuisines"] = top_cuisines(group["members"], group["restaurants"])
    group["options"] = pick_options(group["restaurants"], group["top_cuisines"])
    group["votes"] = []
    group["winner"] = None
    group["status"] = "voting"
    save_groups(groups)
    return redirect(f"/group/{group_id}")


@app.route("/group/<group_id>/vote", methods=["POST"])
def vote(group_id):
    groups, group = find_group(group_id)
    if group is None:
        return bad_link()
    group_id = group_id.lower()

    if group.get("status") != "voting":
        return redirect(f"/group/{group_id}?message=Voting isn't open right now.")

    name = request.form.get("member_name", "")
    restaurant_id = request.form.get("restaurant_id", "")

    option_ids = []
    for r in group["options"]:
        option_ids.append(str(r["id"]))

    if name not in member_names(group):
        return redirect(f"/group/{group_id}?message=Pick your name before you vote.")
    if restaurant_id not in option_ids:
        return redirect(f"/group/{group_id}?message=Pick a restaurant before you vote.")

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

    # Remember who voted from this phone (helps if they joined on another device)
    response = redirect(f"/group/{group_id}")
    response.set_cookie(f"name_{group_id}", name, max_age=COOKIE_DAYS * 24 * 60 * 60)
    return response


@app.route("/group/<group_id>/finish", methods=["POST"])
def finish(group_id):
    # "Show the result now": in case someone never votes
    groups, group = find_group(group_id)
    if group is None:
        return bad_link()
    group_id = group_id.lower()

    if group.get("status") != "voting":
        return redirect(f"/group/{group_id}")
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
    groups, group = find_group(group_id)
    if group is None:
        return jsonify({"error": "not found"}), 404
    version = f"{group.get('status', 'joining')}-{len(group['members'])}-{len(group.get('votes', []))}"
    for v in group.get("votes", []):
        version += f"-{v['restaurant_id']}"      # changes when someone switches their vote too
    return jsonify({"version": version})


if __name__ == "__main__":
    app.run(debug=True)
