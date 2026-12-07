# AI Use: P3 (since HW6)

## 1. Date and AI tools used
**Dates:** December 4–7, 2026
**AI tools:** Claude, GitHub Copilot in VS Code
**Stage:** Stage 4, spec first. We decided what each part should do, then asked the AI to build
it in small pieces and explain each piece.

## 2. What we asked AI to do
- Finish the core flow after HW6: start voting, vote, show the winner, and update everyone's page
  live (our depth item, multiplayer).
- Make the app look like the tools our audience already knows (When2meet, Timeful), then clean up
  the design based on our own sketches.
- Remember who joined from each phone, so people don't have to pick their own name when voting.
- Help us put the app online on PythonAnywhere so our testers could open a link on their phones.
- Fix what broke when friends tested it: "Couldn't load restaurants right now", a neighborhood that
  "couldn't be found", and a dropdown that didn't show up on phones.

## 3. What it did for us
- **Voting:** wrote `voting.py` (top 3 cuisines, the 5 closest matching restaurants,
  counting votes, the winner with ties going to the closer restaurant) and the `start`, `vote`,
  `finish` and `status` routes, and explained each line.
- **Multiplayer:** wrote `static/poll.js`. The page asks `/status` every 3 seconds and
  reloads when someone joins or votes, but not while someone is typing, explained each line.
- **Cookie:** after joining, the app saves the person's name in a cookie, so the vote page
  says "Voting as Charlene" instead of asking.
- **P3 version:** separate pages for each stage, "Join with a code", checks for
  duplicate names and long names, merging overlapping cuisine tags (sushi counts as japanese), a
  safer `save_groups`, and 14 pytest tests.
- **Fixes after testing:**
  - `location.py` now tells "the map search is down" apart from "we couldn't find it". Before, a
    blocked Nominatim looked like a spelling mistake.
  - A real dropdown of 32 Seattle neighborhoods.
  - `saved_restaurants.json` plus `check_neighborhoods.py`: we ask Overpass once for all of
    Seattle from our laptop, save the 20 closest restaurants for every neighborhood, and the app
    reuses them instead of asking Overpass again.
  - 5 Overpass servers instead of 3, and a 15-second wait per server instead of 60.

## 4. How we checked it and what we changed
- **Tests:** 17 pytest tests in `test_app.py` pass (`python3 -m pytest` in the P3 folder). They use
  fake API answers, so they run without the internet. At least 4 are failure cases: Nominatim
  down, Overpass down, nothing found, and a wrong group link or code.
- We ran the app in the browser and clicked through every stage. We tested
  multiplayer with a laptop and a phone at the same time: the laptop updated by itself when the
  phone joined and voted.
- **With real people:** friends from our audience used the deployed app on their phones (see
  `testing.md`).
- **Things that broke and how we fixed them:**
  - "Port 5001 is in use": an old Flask was still running in another terminal tab. We used
    another port, or stopped the old one with Ctrl+C.
  - One test failed because the apostrophe in "Couldn't" turns into `&#39;` in the HTML. We
    changed the test to check a part of the message without the apostrophe.
  - On PythonAnywhere, friends often saw "Couldn't load restaurants right now". Overpass limits
    requests from one address, and every free PythonAnywhere site shares one. Overpass also
    returned 502 (too busy) from our own laptop. We fixed it by saving the restaurants ahead of
    time (`check_neighborhoods.py`), which is 1 request instead of 32.
  - A friend typed "U district" and was told it couldn't be found, even though "u district" is
    in our nickname list. The real cause was Nominatim not answering. We now show a different
    message for that, and we replaced typing with a dropdown.
  - The type-to-search suggestions (`<datalist>`) didn't show up on iPhones, so we switched to a
    normal `<select>` dropdown.
- The When2meet look, then the cleaner design;
  orange/red for buttons and green/red only for what you picked; remembering people by cookie
  instead of accounts; a dropdown instead of typing; saving restaurants ahead of time even though
  they won't update by themselves (we list this as a limitation).

## 5. Reflection
The biggest thing I learned in P3 is that passing every test doesn't mean the app works for real people. All our pytest tests passed, but when my friends tried the app on PythonAnywhere, they couldn't create a group because Overpass kept failing, and a friend was told "U district" couldn't be found even though it was spelled right.
