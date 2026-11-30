# HW6 Progress: Where2Eat

**A user can type a group name and a Seattle neighborhood, and the app finds the 20 nearest
restaurants (Nominatim + Overpass) to make a checklist of cuisines that really exist nearby. The user
shares the group link, and each friend joins with their name and chooses type of cuisines they want, which is
saved in groups.json and still there after the app restarts.**

## Flow diagram
![Flow diagram for creating and joining a group](diagram.png)

## What works now
![Screenshot1](screenshot1.png)
![Screenshot2](screenshot2.png)
![Screenshot3](screenshot3.png)

- **Create a group:** the home page form sends the group name and neighborhood to `/create`.
- **Live API data:** `find_location()` turns the neighborhood into a location with Nominatim (it
  always searches inside Seattle and understands nicknames like "Udist"), and `find_nearby()` asks
  Overpass for restaurants within 500 m, sorts them by distance and keeps the 20 nearest. If the main
  Overpass server fails, it tries two backup servers.
- **Saved data:** the group (name, neighborhood, location, 20 restaurants, members) is saved in
  `groups.json` with load → change → save. It is still there after restarting the app.
- **Group page:** shows the share link, who has joined, and a checklist built from the cuisines of
  the 20 saved restaurants, so every option has a real restaurant nearby.
- **Join:** a friend types their name and checks cuisines; they are saved in `groups.json` and show
  up under "Who's in."
- **Error and empty states:** empty form, neighborhood not found ("Asdfgh"), Overpass failing,
  no restaurants found, an invalid group link, and joining without a name or cuisine each show a
  message instead of crashing.

## What's left for P3 (must-have first)
1. **Put the app online (PythonAnywhere)**, so testers on any Wi-Fi can open the link. Our user
   tests will depend on this.
2. **Start voting:** count the cuisine picks, keep the top 3, and pick the 5 closest restaurants
   with those cuisines.
3. **Voting + live updates (our depth item)** + checking for new members and votes every 3 seconds.
4. **Show the winner** to everyone, with its address.
5. **User testing** with 3 groups, then one change based on what we learn.
6. **Accessibility:** 3 checks (labels on every input, keyboard-only use, messages read by screen
   readers with `role="alert"`).
7. Nice-to-have: a "Copy link" button, a loading message while restaurants load, and merging
   similar cuisines (see below).


## One design decision since P2
We made 2 changes based on our P2 feedback: the search always adds "Seattle" (so "Capitol
Hill" doesn't find Washington, DC), and we added a small nickname list ("Udist" → "University
District") because Nominatim doesn't know those nicknames. We save Nominatim's clean name, so the
group page shows "University District" even if someone typed "U_district."

A drawback we noticed: OpenStreetMap tags overlap, so "sushi," "japanese" and "asian" can all
appear as separate checkboxes. If friends spread their picks across them, the top 3 cuisines could
all be Japanese food and push out other choices. We may merge similar tags in P3.

## Test plan for P3
We'll put the app online first, so testers can open the link on their own devices.

| Who (by role) | How we'll reach them | When |
|---|---|---|
| Roommates who decide on dinner together | Riley will ask them on a weeknight | Wed, Dec 2 |
| Members of a UW student club (RSO) who eat out after meetings | Riley will ask the officers after a meeting | Thu, Dec 3 |
| A church small group that eats together after meeting on Fridays | Charlene will ask the group leader | Fri, Dec 4 |

This leaves the weekend to make one change based on what we learn.