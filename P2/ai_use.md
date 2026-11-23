## 1. Date and AI Tools Used
**Date:** November 22, 2026

**AI Tools:**
- GitHub Copilot Chat in VS Code
- Claude

## 2. What I Asked AI to Do
We ask our AI tools to help us write some codes this time. We write down the general flow and draw out the low fidelity chart and ask ai to generate the code we might need & resharpen confusing concepts

## 3. What it do for me
- Helped us see other instances thats not the happy path, clarified our confusion with steps of our flow use Nominatim, which use Overpass, and which only use our JSON file. - Suggested checkboxes instead of typing cuisines, because OpenStreetMap uses fixed cuisine tags. 
- Wrote `data_sources.py` to test Nominatim and Overpass, and helped us fix it when Overpass timed out and returned a 502 error (it added a longer timeout and backup servers). 
- Tidy our draft of the sections of md

## 4. Reflection
We used AI a lot for coding and testing this time. I think it was really helpful, and I'm also glad that we listed out the user flow and everything we needed beforehand. This made it easier for AI to generate code. AI also asked us questions about things we might have missed, which helped us a lot throughout the process.


## 5. Full AI Chat Transcripts
# Context for Copilot

## Who we are
We're a pair of design students in HCDE 310, learning Python and Flask.

## How we work with AI (Stage 4: spec first)
- Don't write specs or checks for us. Before writing code, ask us for what it should do, its inputs and outputs, and 2 or 3 checks, then wait for our answer. After we write them, you may point out what's missing.
- Build in small pieces. Before you change files, tell us which ones. Don't commit.

## How we like to work
We want you to help us generate the code but give us the clear explanation next to your code. Also make the code easy enough for begineer

## Our project
We are creating an application called Where2Eat that helps groups of people decide where to eat together. We plan to use two APIs, Nominatim and Overpass, to find restaurants based on the group's preferred location and cuisines. To make the decision easier, we will limit the restaurant search to a 500-meter radius around the selected location. The app will then recommend five restaurants based on the group's cuisine preferences. Group members can vote for their favorite restaurant, and the app will show the restaurant with the most votes as the final result.

## Not decided yet
Maximum amount off user to vote on the same application

This is my project

Got it. I'll work with you on Where2Eat the way your context describes: spec first, small pieces, beginner-friendly code with an explanation next to it, I'll name the files before I change any, and I won't commit.

Here's one way to break the app into pieces you could build one at a time. You can reorder them or split them differently:

1. **Location → coordinates.** Send the group's location to Nominatim and get back a latitude and longitude.
2. **Coordinates → nearby restaurants.** Ask Overpass for restaurants within 500 m of that point.
3. **Pick 5.** Filter the restaurants by the group's cuisines and choose five.
4. **Voting.** Let group members vote on the five.
5. **Result.** Show the restaurant with the most votes.
6. **Flask pages.** The forms and pages that tie all of this together.

**Which piece do you want to start with?** For that piece, send me:

- **What it should do**, in a sentence or two
- **Inputs:** what goes in, and in what form (a string, a list, numbers…)
- **Outputs:** what comes back
- **2 or 3 checks:** examples like "if we give it X, we expect Y," including at least one case where things go wrong

Once you send those, I may point out anything that's missing, and then I'll write the code.

You also listed the maximum number of voters per group as undecided. It doesn't block pieces 1–3, so you can leave it for now. You'll need to decide it before you build the voting piece.

(attach flow chart image)
this is my flow chart that ive planned, can u help me make the basic code structure

I'll turn your flowchart into a skeleton: files, routes and empty functions, with comments that map each one to a box in your sketch. I won't fill in the logic yet, since you write the specs first.

Now the HTML pages, one for each screen in your sketch.

I made a skeleton of Where2Eat from your flowchart. It's in where2eat.zip. Every route and function is there with a name and a comment saying what goes in and what comes out, but the functions are still empty TODOs, because you write their specs first.

**How the files map to your flowchart:**

```
where2eat/
├── app.py          ← "The user" column: one route per screen in your sketch
├── apis.py         ← API 1 (Nominatim) + API 2 (Overpass)
├── storage.py      ← every "save into JSON file" box
├── logic.py        ← top 3 cuisines, pick 5, count votes / pick winner
├── data/groups.json
└── templates/      ← "They see" column: create, share, join, lobby, vote, result
```

**Why it's split up this way:** `app.py` only moves data between the other files and the pages. The real work goes in three files: `apis.py` talks to the internet, `storage.py` reads and writes the JSON file, and `logic.py` only does the thinking. The functions in `logic.py` don't touch the internet or files, so they're the easiest to write checks for. That makes them a good place to start.

**Things I noticed in your plan:**

1. **Fixed cuisine list or one from Overpass?** Your screen sketch has a fixed set of buttons (Thai, Chinese, Japanese, Korean…), but your flowchart says Overpass finds the cuisines in that area. The skeleton follows the flowchart. If you'd rather use a fixed list, that's a small change.
2. **Overpass is called twice in your flowchart.** It runs once to find the cuisines and again to find the 5 restaurants. You could call it once when the group is created, save the restaurants to the JSON file, and pick the 5 from that saved list later. That makes fewer API calls and is easier to test. I set up the skeleton this way, but tell me if you want the second call.
3. **How the app knows who is voting.** Each friend's name is remembered in Flask's `session` when they join, so their vote is saved under that name. Votes are stored as a dictionary, so each person gets one vote and voting again replaces it.
4. **Your three undecided choices.** You still need to decide when the result shows up (right away, or after everyone votes), who is allowed to press "Find restaurants," and the maximum number of people per group. All three belong together, so decide them before you build the voting piece.
5. **Nominatim's rules.** Every request has to include a `User-Agent` header naming your app, and you can send at most one request per second. I put a note about this at the top of `apis.py`.

The app already starts and the first page loads. Run `pip install flask requests` and then `python app.py`. Pressing Create won't do anything yet.

**Which function do you want to fill in first?** I'd start with `count_votes` or `top_cuisines` in `logic.py`. For it, send me what it should do, its inputs and outputs, and 2–3 checks.

```python
# data_sources.py: test calls for our two APIs (Section 4 of p2.md)
import requests
import json


HEADERS = {"User-Agent": "HCDE310 Group Restaurant Picker (charlsis@uw.edu)"}


# ---------- API 1: Nominatim (neighborhood -> location) ----------
r1 = requests.get(
   "https://nominatim.openstreetmap.org/search",
   params={"q": "University District, Seattle", "format": "json", "limit": 1},
   headers=HEADERS,
   timeout=10,
)
print("Nominatim URL:", r1.url)
place = r1.json()[0]
print(json.dumps({"display_name": place["display_name"], "lat": place["lat"], "lon": place["lon"]}, indent=2))


lat, lon = place["lat"], place["lon"]


# ---------- API 2: Overpass (location -> ALL restaurants within 1000 m) ----------
query = f"""
[out:json][timeout:25];
(
 node["amenity"="restaurant"]["cuisine"](around:1000,{lat},{lon});
 way["amenity"="restaurant"]["cuisine"](around:1000,{lat},{lon});
);
out center;
"""
r2 = requests.post("https://overpass-api.de/api/interpreter", data={"data": query}, headers=HEADERS, timeout=30)
print("\nOverpass status:", r2.status_code)
restaurants = r2.json()["elements"]
print("Restaurants found:", len(restaurants))


# Collect the cuisines that exist nearby -> these become the checkboxes
cuisines = []
for place in restaurants:
   for c in place["tags"]["cuisine"].split(";"):      # some say "thai;vietnamese"
       if c not in cuisines:
           cuisines.append(c)
print("Cuisines nearby (checkbox options):", cuisines)


print(json.dumps(restaurants[:5], indent=2))           # first 5, for p2.md
```


thats my terminal and my code, why is this not running?


This isn’t a bug in your code: the Overpass server took longer than 30 seconds to answer, so requests gave up. Read the last line, like Card 5:


requests.exceptions.ReadTimeout: ... host='overpass-api.de' ... Read timed out. (read timeout=30)


```py
SERVERS = [
   "https://overpass-api.de/api/interpreter",
   "https://overpass.kumi.systems/api/interpreter",    # backup copy of the same API
]


r2 = None
for server in SERVERS:
   try:
       r2 = requests.post(server, data={"data": query}, headers=HEADERS, timeout=60)
       if r2.status_code == 200:
           print("\nAnswered by:", server)
           break                       # it worked, stop trying
   except requests.RequestException:
       print("No answer from", server, "- trying the next one")


if r2 is None or r2.status_code != 200:
   print("All Overpass servers failed. Try again in a minute.")
   exit()
```


charlene@Charlenes-MacBook-Air hcde310-project % python3 P2/data_sources.py
Nominatim URL: https://nominatim.openstreetmap.org/search?q=University+District%2C+Seattle&format=json&limit=1
{
 "display_name": "University District, Seattle, King County, Washington, 98015, United States",
 "lat": "47.6612984",
 "lon": "-122.3131523"
}
Error from https://overpass-api.de/api/interpreter : 502
No answer from https://overpass.kumi.systems/api/interpreter - trying the next one
All Overpass servers failed. Try again in a minute.
charlene@Charlenes-MacBook-Air hcde310-project %


What can I do if my API keeps failing


All servers failed this time, but your code did exactly the right thing: it tried each one and stopped with a clear message instead of crashing. The problem is the **Overpass servers being overloaded right now**, not your code.


## Try a lighter request


A smaller search is less likely to time out. In the query, change the **radius to 500 meters** and **limit to 20 results**:


```python
query = f"""
[out:json][timeout:50];
(
 node["amenity"="restaurant"]["cuisine"](around:500,{lat},{lon});
 way["amenity"="restaurant"]["cuisine"](around:500,{lat},{lon});
);
out center 20;
"""
```


Also make sure your `SERVERS` list has the **third server** (`overpass.private.coffee`), then run it again. If it still fails, **wait 10–15 minutes** and retry, or try again tomorrow morning before the deadline.


**Quick browser test:** paste this into your browser. If it loads JSON, Overpass is back up:
```
https://overpass-api.de/api/interpreter?data=[out:json];node["amenity"="restaurant"](around:300,47.6613,-122.3132);out 3;
```


## Don't get stuck: keep going on other sections


While you wait, we can do **Section 5 (data model)** and **Section 6 (tech plan)**, since neither needs the real response. You'll come back and paste the Overpass result into Section 4 once it works.




Overpass failing several times tonight is a **real risk** for your final app (imagine a group waiting at the restaurant door). It's worth noting a **Plan B** in Risks: if Overpass stays unreliable, switch to a restaurant API with a free key, like **Geoapify Places**, which uses OpenStreetMap data on its own faster servers. You don't need to switch now; just test Overpass again tomorrow and decide.
