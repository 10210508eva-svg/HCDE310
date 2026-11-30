# AI Use: HW6

## 1. Date and AI tools used
**Date:** November 29, 2026
**AI tools:** Claude
**Stage:** Stage 4, Spec first

## 2. What I asked AI to do
We picked our flow and decided what each step should do. I asked
Claude to recheck my understanding of instructions of the HW6, and help me refine my diagram based
on the prev diagram (P2). I asked it to re-explain one by one to make sure I understnand.

## 3. What it did for me
- Refine our `diagram.png` from our base flow.
- Wrote the code for each step, and I typed it in myself: the home form and `/create` route,
  `places.py` (Nominatim, with "Seattle" added and a nickname list), `restaurants.py` (Overpass with
  backup servers, sorting by distance, keeping the 20 nearest), `storage.py` (load and save
  `groups.json`), the group page with the cuisine checklist, `group.html`, and the `join` route.
- Explained each part, marked which parts I need to explain clearly for CC2, and gave me what-if
  questions to practice.
- Helped me fix problems: Flask not installed (we made a `.venv`), a line indented inside the wrong
  `if`, an empty `restaurants.py` that wasn't saved, and a `git push` permission error.

## 4. How I checked and changed it
- I ran every step in the browser before moving on:
  - empty form → "Please add a group name and a neighborhood."
  - "Udist" and "U_district" → found University District; "Asdfgh" → "We couldn't find 'Asdfgh'."
  - "University District" → 20 restaurants found, and the group was saved in `groups.json`
  - joining with no cuisine checked → the message, and nothing saved
  - joining with a name and cuisines → I appeared under "Who's in" and in `groups.json`
  - after restarting Flask, the group and members were still there
- I tested Nominatim myself in the browser ("Udist" returned nothing, "U_district" worked), which is
  why we added the nickname list.
- I changed the plan: the 20 restaurants are only used for the cuisine checklist and aren't shown on
  the page. We decided not to add a "Did you mean...?" step, to keep the flow simple.
- I added my own # comments to the main parts of the code (where data comes in, load → change →
  save, and the error checks).

## 5. Reflection
Building it one arrow of the diagram at a time helped me understand how the parts connect from the form
sends data to a route, the route calls the APIs, and the JSON file keeps the data between restarts.
Testing each step myself caught real problems, like a line indented in the wrong place that would
have crashed the app. I learned that the AI can write working code fast, but I still have to run it,
check the saved file, and make the decisions from my ideas.

## AI Chat summary

I'm starting HW6, and I want to make sure I understand the assignment before coding. Can you explain what exactly we need to accomplish? I'm a little confused about how HW6 connects to P2 and P3.


HW6 is a checkpoint between P2 and P3. You don't need to finish your entire application yet. You only need to make one complete user flow work from beginning to end.

For your project, we decided to focus on creating a group and joining an existing group.

The flow should work like this:

1. A user enters a group name and neighborhood.
2. The Flask app receives the information.
3. Python uses Nominatim to find the neighborhood.
4. Python uses Overpass to retrieve nearby restaurants.
5. The app keeps the 20 nearest restaurants.
6. The group is saved in `groups.json`.
7. Other users can open the group link and join by entering their name and selecting cuisines.
8. Their information is saved to the same JSON file.

Remember, the important part is that the user can complete the flow through your actual web interface, not just through the terminal.

---


We already have a diagram from P2. Should I make a completely new one, or can I use the previous diagram?



You can use your P2 diagram as a starting point. However, HW6 requires a more detailed flow diagram that represents what your code actually does now.

I recommend refining the existing diagram rather than starting from scratch.

Make sure it includes:

- The user's input.
- The Flask route that receives the input.
- The API calls.
- What happens to the returned data.
- The JSON file, including both loading and saving.
- What the user sees.
- A dashed arrow showing what happens if an API fails or no results are found.

Also, label the arrows with the variables carrying the information. This is especially important because your CC2 questions will start from the diagram.

---


Can we build the code one step at a time? I don't want to just copy code without understanding what it does. Please explain every important line and give me simple examples.



Absolutely. Let's build it one part at a time.

We'll start with `app.py`, which is the main Flask application.

The home page contains a form where the user enters a group name and neighborhood. When the form is submitted, Flask sends the information to the `/create` route.

For example:

```python
@app.route("/create", methods=["POST"])
def create():
    group_name = request.form.get("group_name", "").strip()
    neighborhood = request.form.get("neighborhood", "").strip()
```

Here's what each part means:

- `@app.route("/create", methods=["POST"])`: tells Flask that this function handles POST requests sent to `/create`.
- `request.form.get(...)`: retrieves information submitted through the HTML form.
- `strip()`: removes unnecessary spaces at the beginning and end.

For example, if someone enters `"  Dinner Group  "`, `.strip()` turns it into `"Dinner Group"`.

You should also validate the input before continuing. If the group name or neighborhood is empty, show an error message instead of calling the APIs.

---


How can i add Seattle to the neighborhood search? What happens if the user only types University District?

**Claude:**

Adding Seattle helps make the search more specific.

For example, there could be multiple places with similar names in different cities.

Instead of searching for just `"University District"`, we search for `"University District, Seattle"`.

This reduces ambiguity and helps Nominatim return the intended location.

We also need to consider what happens if Nominatim cannot find the neighborhood. In that case, the application should display a helpful error message rather than continuing with invalid coordinates.

---


Can you explain how `restaurants.py` works, especially the backup servers and sorting by distance?


The purpose of `restaurants.py` is to retrieve restaurants around the coordinates returned by Nominatim.

We use Overpass to query OpenStreetMap data.

We also added backup Overpass servers because the main server might be unavailable or take too long to respond.

After receiving the restaurant data, the code sorts the restaurants by their distance from the selected neighborhood.

For example, imagine the API returns:

- Restaurant A: 500 meters away.
- Restaurant B: 200 meters away.
- Restaurant C: 800 meters away.

After sorting, the order becomes B, A, C.

We then keep the 20 nearest restaurants.

This is useful because we want the group to have a manageable list of nearby restaurants rather than hundreds of results.

---


I don't understand why we need `storage.py`. Can't we just keep the group information in a Python variable?


A regular Python variable only exists while your application is running.

If you restart Flask, that information disappears.

That's why we use a JSON file to store the groups.

Your `storage.py` handles two main operations:

- `json.load()` reads previously saved information.
- `json.dump()` writes updated information back into the file.

The important pattern is:

**Load → Change → Save**

For example:

1. Load all existing groups.
2. Add a new group to the list.
3. Save the updated list.

We also need to check whether the JSON file exists. When someone runs the application for the first time, the file might not exist yet.

In that situation, we start with an empty list:

```python
if not os.path.exists(DATA_FILE):
    return []
```

This prevents the application from crashing when there is no saved data yet.

---


Can you re explain the join route? What happens when someone joins a group?


When a user opens a group link, the application retrieves the group's information from `groups.json`.

The user sees a page containing a cuisine checklist.

When they submit the form, the `/join` route receives their name and selected cuisines.

The application checks whether the user entered a name and selected at least one cuisine.

If the cuisine list is empty, the application displays an error message and doesn't save the member.

If the input is valid:

1. Load the existing groups.
2. Find the correct group.
3. Add the new member and their selected cuisines.
4. Save the updated groups.
5. Redirect the user back to the group page.

This way, the group page can show everyone who has joined.

---


I noticed that the 20 restaurants aren't actually displayed on the group page. Why are we still saving them?


The restaurants are part of the group's saved data and will be useful for the next stage of the project.

For HW6, we are focusing on creating and joining groups, so we don't need to implement the voting functionality yet.

For P3, we can use the saved restaurants and everyone's selected cuisines to:

1. Identify the top three cuisines.
2. Show up to five restaurants from those cuisines.
3. Let group members vote.
4. Display the winning restaurant.

This keeps the HW6 scope manageable while preparing the data structure for P3.

---


I encountered some problems while setting up the application. Flask wasn't installed, and I also had some issues with indentation and saving my Python files. Can you help me understand how to fix them?


Let's troubleshoot them individually.

First, Flask wasn't installed in your current Python environment. We created a virtual environment using:

```bash
python3 -m venv .venv
```

Then activated it and installed the required packages.

Second, Python uses indentation to determine which statements belong inside a function, loop, or conditional statement. If a line is indented incorrectly, it can cause an error or change how the code behaves.

Third, make sure `restaurants.py` is actually saved before running your application. An empty file won't contain the functions that `app.py` expects to import.

Finally, the Git push permission error is related to repository access, not your Python code. We need to check that your Git account has permission to push to the team repository.

---


I also want to understand what happens when someone refreshes the website. How do I make sure that refreshing the page doesn't create another group or restart everything?


A redirect helps prevent the browser from resubmitting the form when the user refreshes the page.

In your `/create` route, after the group is successfully saved, we use:

```python
return redirect(f"/group/{group_id}")
```

Here's what happens:

1. The user submits the create-group form.
2. Flask receives the POST request.
3. The application creates and saves the group.
4. Flask redirects the browser to the group's page.
5. The browser opens the new URL.

For example, the browser moves from `/create` to `/group/k7f2a9`.

Why is this useful?

Because `/create` is a POST request that changes data. If the browser stays on that page and the user refreshes, the browser might submit the same form again and create a duplicate group.

After redirecting, refreshing the group page simply loads the existing group again.

Think of it like ordering food at a restaurant. You place your order at the counter, and then someone tells you to go to table 12. If you refresh your memory of where you're sitting, you don't place the order again. You're still at table 12.

One important distinction: the redirect doesn't prevent Flask from restarting. It prevents the browser from repeating the original POST request when refreshing the resulting page.
