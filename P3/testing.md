# Testing

## Testing with People

We sent the link to friends who eat out in groups and asked them to try Where2Eat on their own phones and laptops.

### Who tried it

| Tester | How they're in our audience |
|---|---|
| 1 | A member of Riley's RSO (student club) whose group often eats out together after meetings |
| 2 | Riley's roommate, who often decides with roommates where to eat |
| 3 | A friend from Charlene's church group, who regularly eats out with the group |

### What we asked them to do

1. Create a group with a group name and a neighborhood, and send us the group link.
2. Join the group through the link, and also try joining with the group code.
3. Pick cuisines and vote on a restaurant.
4. Open the Google Maps link on the result page to check that it works.

### What we saw

- Testers were able to create a group, join through both the link and the code, pick cuisines, vote, and open the Google Maps link.
- Sometimes the app showed "Couldn't load restaurants right now. Try again in a minute." We found that the Overpass API (which finds the restaurants) sometimes didn't respond.
- One tester typed "U district" and was told the neighborhood couldn't be found, even though it was spelled in a way our nickname list knows. The real cause was the map search (Nominatim) not answering, but the app showed the same message as a spelling mistake.
- When we tried the type-to-search suggestions on a phone, they didn't show up.

### One change we made because of it

Because testers sometimes got the "Try again in a minute" message, we increased the number of Overpass servers the app tries from three to five, so that if one server is down, the app tries another. The API still sometimes didn't respond, so we also started saving restaurant information in our JSON file ahead of time. This makes creating a group faster and means we call the API less often.

Because of the "U district" problem, we also replaced typing the neighborhood with a dropdown of 22 Seattle neighborhoods (it works on phones and can't be misspelled), and the app now shows a different message when the map search is down ("Couldn't reach the map search right now") than when a neighborhood isn't found.

## Run Check

**Who ran it:** a friend from our RSO, outside our team, cloned our repository and ran the app on her own computer, following only the steps in our README.

**Where she got stuck:** the setup went smoothly, and she got the app running without our help. The only problem was that the Overpass API didn't respond at first. After waiting and trying again, it worked, and the list of cuisines appeared. We then both joined the same group, picked cuisines, and voted, to check that the multiplayer features worked across two computers.

**What we fixed:** the same Overpass problem testers saw, so we made the changes described above: more backup servers, and saving restaurant information in our JSON file.

## Tests

### Automated tests (`pytest`)

Run from the `P3` folder with `python3 -m pytest -v`. The tests use a temporary `groups.json` and fake API answers, so they don't need the internet.

| # | Test | What it checks | Result |
|---|---|---|---|
| 1 | `test_empty_form_shows_message` | Submitting an empty form shows "Please add a group name and a neighborhood." | Pass |
| 2 | `test_neighborhood_not_found` | A neighborhood that isn't found shows "We couldn't find ... in Seattle. Pick a neighborhood from the list." | Pass |
| 3 | `test_nominatim_down_shows_message` | When the map search (Nominatim) is down, users see "Couldn't reach the map search right now", not a spelling message | Pass |
| 4 | `test_overpass_down_shows_message` | When the restaurant API is down, users see "Couldn't load restaurants right now" instead of a crash | Pass |
| 5 | `test_reuses_saved_restaurants_when_overpass_is_down` | When Overpass is down, a group can still be created using the saved restaurants | Pass |
| 6 | `test_no_restaurants_found` | A neighborhood with no restaurants suggests trying another neighborhood | Pass |
| 7 | `test_wrong_link_and_wrong_code` | A wrong group link or code shows a friendly message | Pass |
| 8 | `test_same_name_cannot_join_twice` | Two people can't join with the same name | Pass |
| 9 | `test_broken_groups_file_does_not_crash` | An empty or broken `groups.json` doesn't crash the app | Pass |
| 10 | `test_create_shows_share_page` | Creating a group shows the share page with the link | Pass |
| 11 | `test_create_join_vote_and_winner` | Full flow: 2 people join, vote, and everyone sees the winner, which is saved in `groups.json` | Pass |
| 12 | `test_join_remembers_name` | After joining, the app remembers your name (cookie) on the lobby and vote pages | Pass |
| 13 | `test_vote_for_restaurant_not_in_options_is_rejected` | A vote for a restaurant that isn't an option isn't saved | Pass |
| 14 | `test_status_changes_when_someone_joins` | The live-update check notices when someone joins (multiplayer) | Pass |
| 15 | `test_top_cuisines_and_options` | The most-picked cuisine comes first, and there are at most 5 restaurant options | Pass |
| 16 | `test_cleaning_input_and_cuisines` | "Udist, Seattle" becomes "University District," and similar cuisines are merged | Pass |
| 17 | `test_make_restaurants_keeps_only_close_ones` | Only restaurants within 500 m with a name are kept | Pass |

**Result:** 17 passed.

### Checks by hand

| # | What we tried | What should happen | Result |
|---|---|---|---|
| 1 | Create a group, then join through the share link | The join page opens for that group | Pass |
| 2 | Join with the 6-character group code | The same group opens | Pass |
| 3 | Two people on different computers pick cuisines and vote | Each person's page updates within a few seconds, and both see the same winner | Pass |
| 4 | Click "Get directions" on the result page | Google Maps opens with directions to the winning restaurant | Pass |
| 5 | Create a group while the Overpass API isn't responding | The app shows "Try again in a minute" instead of crashing, and works when we try again | Pass |
| 6 | Run `check_neighborhoods.py` on our laptop | Every neighborhood in the dropdown gets restaurants saved in `saved_restaurants.json` (22 of 22) | Pass |
| 7 | On the deployed site, create a group in Downtown on a phone | The group is created right away, using the saved restaurants | Pass |
| 8 | Open the neighborhood dropdown on a phone | The phone's own picker shows the 22 neighborhoods | Pass |
