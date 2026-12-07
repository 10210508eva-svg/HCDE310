# Where2eat

**Try it:** https://charlenesiswanto.pythonanywhere.com
**Demo video:** TODO: add the link
**Team:** Charlene Siswanto and Riley Fang

## Who It's For

Our target audience is groups of around 4–8 people who want to eat out together but struggle to decide where to eat. Sometimes, it can take a long time to find restaurants and gather feedback from everyone. Some people may also feel uncomfortable expressing their preferences or disagreeing with others in the group.

Where2eat aims to simplify the decision-making process, reduce the time spent discussing restaurant options, and encourage everyone in the group to share their opinions and participate in making a collective decision.

## What They Get

Where2eat combines location-based restaurant discovery, restaurant information, and collaborative decision-making into a single platform. Users only need to enter a neighborhood name, and our application will generate nearby restaurant options and cuisine types. People can then make decisions together on the same platform.

Instead of searching for restaurants on a map, sharing links in a group chat, and asking everyone for their opinions, users can do all of these things within the same application.

You can't get this by opening our sources in separate tabs: Nominatim only gives a location, and Overpass gives a raw list of every restaurant nearby. Where2eat combines them with everyone's cuisine picks, narrows them down to 5 nearby options the group actually wants, and collects the votes in one place.

We think existing restaurant discovery tools like Yelp are more focused on helping individuals find restaurants, while Where2eat helps a group reach a shared decision.

## Design Choices, and Why

### Where It Lives

It is a web application. We chose to make a web application because it is easier for users to access. Users can open it in their browsers without needing to download anything. This also makes it easier to share with friends when deciding where to eat.

### When It Acts

Our application starts working when users enter a group name and pick a neighborhood from a dropdown of 22 Seattle neighborhoods. We want to generate restaurant options based on the neighborhood they choose rather than tracking their locations. We first let people type the neighborhood, but a tester's search failed, so we switched to a dropdown: no spelling mistakes, and it works on phones.

After that, the app acts when people do something: when a friend joins, when someone clicks "Find restaurants", and when someone votes. While people are on a group page, the page checks for changes every 3 seconds, so everyone sees new members and votes without refreshing. When everyone has voted, the winner shows automatically. If someone never votes, anyone can click "Show the result now".

Users also don't need to create their own accounts when using Where2eat. We only need their names. We also limit the number of restaurants shown at the final voting stage because we don't want users to feel overwhelmed by too many options.

### What It Remembers

The application uses JSON storage to remember group information and restaurant options. This allows users to access an existing group through its unique group code or link, even after the server restarts.

Each phone also remembers who joined from it (a cookie that lasts 2 days), so when voting starts the page says "Voting as Charlene" instead of asking people to pick their name.

### What Happens When Things Go Wrong

We considered several situations where something might go wrong:

- If users leave a required field empty, the application asks them to complete the information.
- If the map search (Nominatim) doesn't answer, the app says "Couldn't reach the map search right now. Try again in a minute."
- If the neighborhood cannot be found, the app asks them to pick one from the list.
- If the restaurant API (Overpass) is unavailable, the app first tries 4 backup servers. If none answer, it shows "Couldn't load restaurants right now. Try again in a minute."
- To make that rare, we saved the restaurants for every neighborhood in the dropdown ahead of time (`saved_restaurants.json`), so the app usually doesn't need to call Overpass at all.
- If no restaurants are found, the application suggests trying another neighborhood.
- If someone joins with a name that's already taken, the app asks them to add their last initial.
- If someone opens a wrong link or types a wrong group code, the app says the group wasn't found.
- If someone tries to join after voting started, the app tells them voting already started.
- If someone never votes, anyone can click "Show the result now".

We want users to understand what went wrong and what they can do next instead of just seeing an error. We have different error messages for each type of error.

## Technical Choices, and Why

### Two Outside Resources

- **Nominatim API**: We use it to convert the neighborhood entered by the user into geographic coordinates (latitude and longitude). We chose this API because it allows users to search using familiar neighborhood names.
- **Overpass API**: We use it to retrieve nearby restaurants from OpenStreetMap based on the coordinates provided by Nominatim.

These two APIs work together to find restaurants within a 500-meter radius of the location entered by the user. We use Python to connect these two APIs and process the information we get from them: we keep the 20 closest restaurants, clean up their cuisine tags (for example "sushi" and "ramen" both count as Japanese), take the group's top 3 cuisines, and pick the 5 closest restaurants that match.

Overpass is free but often busy, and on PythonAnywhere it often refuses requests ("too many requests"), because every free PythonAnywhere site shares one internet address. So we wrote `check_neighborhoods.py`: it asks Overpass once for every restaurant in Seattle, picks the 20 closest for each neighborhood, and saves them in `saved_restaurants.json`. The app checks that file first and only calls Overpass for a neighborhood it hasn't saved yet. No API keys are needed.

### Depth Item: Multiplayer

Our depth item is multiplayer. Where2eat requires input from multiple users to get the final restaurant selection. We want everyone in the group to have a chance to share their preferences instead of having only one person make the decision for everyone.

How it works: every group page runs `static/poll.js`, which asks the server (`/group/<id>/status`) every 3 seconds whether anything changed. The server answers with a short "version" made from the stage, the number of members, and the votes. When the version changes, the page reloads, so everyone sees new people in the lobby, the vote counts, and the winner. It doesn't reload while someone is typing, so their name doesn't disappear.

- **Feedback:** the lobby shows who's in and which cuisines are most picked. The vote page shows "2 of 4 voted" with names, and the vote count on each restaurant.
- **Empty:** before anyone joins, the page says "No one has joined yet. Be the first!" "Find restaurants" needs at least one person.
- **Wrong:** people can change their vote until everyone has voted. If no restaurants match the top cuisines, the page says so and suggests a different neighborhood.

Our application is designed for groups of around 4–8 people.

### What We Save in JSON

We use a JSON file to store group information, including:

In `groups.json`, one entry per group:

- Unique group ID (the 6-character share code)
- Group name
- Neighborhood
- Longitude and latitude
- The 20 nearest restaurants (name, address, cuisines, distance)
- Members: each person's name and the cuisines they picked
- Status: joining, voting, or done
- Top 3 cuisines and the 5 restaurant options
- Votes: who voted for which restaurant
- The winner

In `saved_restaurants.json`: the 20 nearest restaurants for each neighborhood in the dropdown, so we don't have to ask Overpass every time.

We chose JSON because it is easy to read and allows us to save and retrieve group information without needing a separate database.

## How to Run It

1. Clone our GitHub repository:

   ```bash
   git clone https://github.com/10210508eva-svg/HCDE310.git
   ```

2. Navigate to the project folder:

   ```bash
   cd HCDE310/P3
   ```

3. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

4. Activate the virtual environment:

   **macOS:**

   ```bash
   source .venv/bin/activate
   ```

   **Windows:**

   ```bash
   .venv\Scripts\activate
   ```

5. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. No `.env` file is needed: our APIs don't use keys (see `.env.example`).

7. Run the Flask application:

   ```bash
   flask --app app run --port 5001
   ```

   (We use port 5001 because on Macs, port 5000 is often taken by AirPlay.)

8. Open the app in your browser: [http://127.0.0.1:5001](http://127.0.0.1:5001)

9. Optional: run the tests (they use fake API answers, so they don't need the internet):

   ```bash
   python3 -m pytest
   ```

## Deployment

It's online at **https://charlenesiswanto.pythonanywhere.com** (free PythonAnywhere account). Anyone in the group can open the link on their phone; nothing to install.

## What's Hand-Written vs. AI-Generated

We planned the flow, the design and every decision ourselves, and most of the code was written by AI (Claude and TODO, Riley's tool) from our specs, then tested by us. Details, including what broke and how we checked it: [P3/ai_use.md](ai_use.md).

## Limitations

1. **Only 22 Seattle neighborhoods.** Nominatim gives the middle point of a neighborhood. For places like Ballard, Green Lake and Magnolia, that point is houses or a lake, so a 500 m search finds almost no restaurants, and we took them out of the dropdown.
2. **Saved restaurants don't update by themselves.** Because Overpass often fails on PythonAnywhere, we saved the restaurants ahead of time. New or closed restaurants won't show up until we run `check_neighborhoods.py` again.
3. **OpenStreetMap has gaps.** Some restaurants have no cuisine tag or no address, so they're skipped or shown without an address, and there are no ratings, prices or opening hours.
4. **Anyone with the link can vote as anyone.** We remember people with a cookie instead of accounts, to keep it quick. On a different phone, someone could pick another person's name.

## Next Steps

1. **Let the group pick a main street or drop a pin on a map** instead of a neighborhood (from testing: a tester's search failed, and neighborhoods like Ballard find nothing from their middle point). This would bring back every neighborhood and put the search where the restaurants are.
2. **Refresh the saved restaurants automatically**, for example a scheduled task that runs `check_neighborhoods.py` once a week, so new restaurants show up.
3. **Show more about each option**, like opening hours, price or a link to the menu, so people can vote without opening another app. TODO: change this to something your testers asked for, if they asked for something.

## Demo video
<video src="demo.mp4" controls width="100%"></video>


https://github.com/user-attachments/assets/427f4a2e-9194-44c8-8d4b-7e7d9ba836bd

