from places import find_location
from flask import Flask, render_template, request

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

    # Temporary: show what Nominatim found. Next step replaces this with Overpass.
    return f"Found {location['name']} at {location['lat']}, {location['lon']}"