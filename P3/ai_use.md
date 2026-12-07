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

## 6. AI transcript

do you remember my where 2 eat project?

Yes!! I remember your Where2eat project for HCDE 310 that you're working on with Charlene.

 Project overview

Where2eat is a group restaurant decision-making web app designed to help friends decide where to eat together without endless discussions or indecisiveness.

User flow

1. A user creates a group by entering a group name and neighborhood.
2. The app finds nearby restaurants within a 500-meter radius.
3. The app generates a unique six-character group code.
4. Friends join the group using the shared code.
5. Group members select or vote on restaurant options.
6. The group narrows down the options and makes a final decision.

 Technical implementation

Frontend: HTML, CSS
Backend: Python, Flask
Location search: Nominatim API
Restaurant search: Overpass API
Data storage: JSON
Group code: UUID
Version control: GitHub
Team responsibilities

- You: Backend development, app.py, api.py, API integration, and JSON data storage.
- Charlene: UX design, HTML templates, and frontend implementation.
Where we left off

- Completed the initial user flow and low-fidelity wireframes.
- Successfully implemented JSON saving and loading.
- Documented your AI usage.
- Tested the initial functionality with your friend.
- Identified some usability concerns around restarting restaurant selection.
- Planned additional user testing and preparation for your P3 final presentation.
- Most recently, we were discussing potential UI color palettes and visual identity for Where2eat.

Your GitHub repository is HCDE310 (https://github.com/10210508eva-svg/HCDE310?utm_source=chatgpt.com).

I remember your previous progress, although I haven't seen your latest code or design updates yet.

Are you working on the final UI design, the P3 requirements, or your final presentation now? I can continue from where we left off!

I need my actual app first, help me write the app part for the whole process, did you saw the diagra,, you cna also make ui for it, i'm thinking to have different file like what we do for our hw6, we going to have restaurant.py, location.py, app.py and have couple html page, here is the wireframe we had before. please make it and we have some prewrite code in hw6. I also have a high fidelity idea i like, i have attatched the pic, when you use html to make your ui, try to make it similar to this., give me the code and i will update it and also make sure it is work
attatched flowchart and wireframe

I'll build the full app in a P3 folder, using your hw6 code as the base, the wireframe for the screens, and the mockup for the look. Then I'll test it and send it to you.

All 14 tests pass. Next I'll run the app and take screenshots of each page to check the design.

The whole flow works with two people, and the pages update by themselves. Now I'll check how each page looks.

Everything works and matches the mockup. One fix: on the home page, the fork and knife overlap the plate. I'll space them out.

The server was still showing the cached old page, so I'll restart it and check again.

The home page looks right now. I'll rerun the tests and the two-person walkthrough, then package everything.

The app is built and working: download P3.zip and unzip it into your repo as the P3 folder, so your README's cd HCDE310/P3 step works. where2eat-screens.png shows each screen of the finished app.

I tested it two ways, and everything passed:
- Automated tests: all 14 tests in test_app.py pass.
- Two-person walkthrough: I ran the app in a browser as two people on separate "phones." One made a group, the other joined with the code, both voted, and both saw the winner. Each person's page updated by itself within 3 seconds.

One limit: this workspace can't reach Nominatim and Overpass, so the walkthrough used made-up restaurant data. Run it once on your laptop to confirm the real API calls work.

How it follows your wireframe:
1. Home: group name and neighborhood, styled like your mockup, with the plate illustration, "Let's eat!", and "Join with a code."
2. Share page: the link with a Copy button that shows "Link copied!", plus the 6-character code.
3. Join page: the friend's name and cuisine chips. Each chip shows how many nearby restaurants serve that cuisine.
4. Lobby: who's in, a bar chart of the cuisines picked, and "Everyone's in, find restaurants."
5. Vote page: 5 restaurant cards with live vote counts. People can change their vote, and "Show the result now" ends voting early.
6. Result page: "Top vote" with the winner and a Get directions button, then the others with their vote counts.

Files:
- Python:
  - app.py: the routes
  - location.py: Nominatim
  - restaurant.py: Overpass
  - voting.py: counting picks and votes
  - storage.py: saving to groups.json
- Pages: 8 templates in templates/
- Style and updates: static/style.css for the look, and static/poll.js for the 3-second updates
- Project files: requirements.txt, .env.example, .gitignore, test_app.py

Fixed from the hw6 code and your Limitations list:
- Duplicate names: the same name can't join twice.
- Broken save file: an empty or broken groups.json no longer crashes every page.
- Bad Nominatim answers: the app shows a message instead of crashing.
- Loading message: "Finding restaurants..." appears while the APIs load.
- Overlapping cuisines: similar ones are merged, like sushi and ramen into Japanese.
- Neighborhood input: typing "University District, Seattle" now works too.

To run it (run each command on its own line):

cd P3
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py

Then open http://127.0.0.1:5000.

To test it as two people, open the group link in a second browser or a private window.

Since some of these limitations are now fixed, update the Limitations section of the README I gave you before you submit.

Size it not right on laptop, can you fix it and give me another html file for all them, it can be like this but with the ui i like, try again please
attatched the example design we have in our hw6

That screenshot is your partner's deployed hw6 version, not the new design. I'll check how my new design looks at laptop size, then make it fit wide screens.

That edit script went wrong partway through, so I'll rewrite the pages cleanly instead.

Now the CSS, so the pages use the full width on laptops:

Now I'll check every page at laptop size (1440 px) and phone size.

The laptop layouts work now. I'll quickly confirm the phone versions didn't break.

Phones still look right. I'll package it up.

The pages now fit a laptop screen and still work on phones. Download the updated P3.zip, and see where2eat-laptop-screens.png for how each page looks on a laptop.

What changed on laptops:
- Home: the plate and "Good food. Better company." are on the left and the form is on the right, so everything fits on one screen.
- Share, join, and join-with-code pages: the form is centered at a comfortable width instead of stretched across the screen.
- Lobby: "Who's in" and "Cuisines picked" sit side by side.
- Vote: the restaurant cards are in two columns.
- Result: the winner is on the left and all the votes are on the right.

On phones, every page is still one column, like before.

To update your copy, replace these files in your P3 folder with the new ones from the zip. No Python files changed.
- everything in templates/
- static/style.css

I tested it again: the 14 tests pass, and I walked through the whole flow as two people at both laptop and phone sizes.

The screenshot you sent is the old hw6 version, deployed at charlenesiswanto.pythonanywhere.com. That site will keep showing the old design until whoever deployed it (probably your partner) uploads the new P3 files to PythonAnywhere and reloads the app.

I open it but it keep loading and I think something in the code went wrong, can chek it again, is api work properly

The page is waiting on the restaurant API. I'll check whether Nominatim and Overpass are answering right now.

The app wasn't broken. It was waiting on Overpass, the free restaurant server, which is often slow. The old code could wait up to about 3 minutes (60 seconds for each of 3 servers) before giving up.

I couldn't test the real APIs from here, because this workspace blocks outside websites. Your computer can reach them.

What I changed (in the new P3.zip):
- Shorter wait: each restaurant server now gets 20 seconds before the app tries the next one. You'll get restaurants or a "Try again in a minute" message within about a minute, instead of loading forever.
- Progress in the terminal: it now prints which server it's asking and what happened ("answered!", "no answer after 20 seconds", or "error 429/504"), so you can see what's going on.
- New check_apis.py: a quick way to test whether the APIs are working right now.

What to do:

1. Replace these two files in your P3 folder with the ones from the zip, and add the new script:
   - restaurant.py
   - templates/home.html
   - check_apis.py (new)
2. Stop the app with Ctrl+C, then check the APIs:

   python check_apis.py

   - If Nominatim shows a location and at least one Overpass server says OK, the APIs are fine. Run python app.py and try again.
   - If every Overpass server says NOT WORKING, the free servers are busy right now. That's your Limitation #3, not a bug in your code. Wait a few minutes and try again.
3. Start the app again:

   python app.py

   Then watch the terminal while you click Let's eat!

If it still doesn't work, send me a screenshot of what check_apis.py prints, and I'll know which API is the problem.

what are the good ui for where to eat, do you think what color will be good

For your Where2eat app, since it's designed to help friends quickly decide where to eat together, I would make the UI feel playful, welcoming, social, and slightly retro rather than like a traditional restaurant search platform.

1. Color palette ideas

Option A — Tomato & Butter Cream
#D94432
#F8E8A6
#FFF9EF
#292923
#E9B9A8

Food Delivery App by Lunara on Dribbble
https://images.openai.com/static-rsc-4/D0iR1vCoYip7OdANlL6v2a76deciK_zMcK1bI-aGQYeFupFwGVnQTyze2k5wmM4LUvgsrPVpc5yCaXwGgDskWg1CzjJwxwW9xoGCkmAPIssgpLB4EnkABZj6uqzOJARJwPKpcDT9aHmOu90QtdWIjGGeqCa6FmuM_QCIH691u_k?purpose=inline

EMMYS Pizza Branding :: Behance
https://images.openai.com/static-rsc-4/T0jayd1maRbPOh0XgQHGdD1l3MOmXWoSnaqK1MtDrMatmwT1Y_EjrR3M6yeXWqaXJcPmrRCExAZIts_nKNjECKXorrTqa2Y472TVTu-1SgvgZb88_H43nhJKkO-9GcduONWL26K9Z_8zIz3x3MD0aa-Y77t-2MeoU4uvWL5CgjM?purpose=inline

Piatto Rustico :: Behance
https://images.openai.com/static-rsc-4/zlPUCMKBVoSR2CYYmYob4qc4xq4vo7yYps1hH_gbD5UgNnv6yAP2uaqcJKMlFwTKmAnJP5eKy6xB3N3KCBFO6WSwX-PObq4CZCf0vW8BF3_2h2wS6pHf1qWeMrfh4ZjKcJOwd9Wuhctg5W4oc4b_YNg86pu8sL3VznVUeUDX4Lo?purpose=inline

Warm, energetic, and appetizing. It gives your app a distinctive personality and works really well with playful illustrations.

Option B — Matcha & Peach
#426B49
#C9D9AD
#FFD0B5
#FAF8F0
#28382D

Food delivery app UX/UI design by Alesya on Dribbble
https://images.openai.com/static-rsc-4/rnYNteX-95Mmjik35luy4BWZQhOS6Nt3t8F4nhcwTZzdWD7NRDX1bBV3e2M4wqFOK-QpcLHGZiFHCGV0RvbKscRsQIdWypNmP1fE1RtMn8NPwGzh88jtDg6fB8hqr_lwWiAP7kNtgHpWuYkLXzPks0_9u0VIBag-x9vhoHWe1po?purpose=inline

Food app concept - recipes and ingredient delivery by Paula Matuszek for Symetria UX on Dribbble
https://images.openai.com/static-rsc-4/uWBn_9pMF-Ag54wZgR7FFEplZmZKY91riHzOgQ7gALqEKuBj4OnCgOjK9xE0EosJCFUmmfz8T6dr5lz2D9lBiB1OoGjBxUeF3a507xcWqkgxjJtNEKXJEKxIFTbd_zmJ-WJnzlNiSEaoUBHUU_cS2J8Oit52rDl5H2VJcam_9nM?purpose=inline

Food Delivery App Design by Mr. Anis on Dribbble
https://images.openai.com/static-rsc-4/E5Lo3WRq23Fz-jHmnFN1ZgcJmKTq7WMzXstfCV-3gccBAsnLgo_v2ux_WERs8Tad6cq7ZajSCYovNBXwzGrjUmqGIkhOqQR9KaEVAVkJ7hner2BvmdMSPR23SCJ4qrFYlhKenYRg7f_UBTL6FOGnwJ80XYMBdnFBM0igI91ftbc?purpose=inline

Fresh, cozy, and friendly. Good if you want a softer, more aesthetic design.

Option C — Tangerine & Lavender
#F47C36
#DCD2FA
#FFF5E6
#332B40
#FFC68C

Nibble App | UX/UI Case Study :: Behance
https://images.openai.com/static-rsc-4/h9YdknmYimfOsrt_BScMC34Pyp6uYN5QMPoMU-XmE2omQJtdGKPTawBb74iCazSjaCl_RGigWPHWhH2poWOY9wLDKkpqq5OX6suqTLbgjqXULBC5THuYtigMZIoQgXY2LTHNcLd6yXa2W2id0VicWLs83PeCwtRDc_fn4L_q6FI?purpose=inline

Social Dining Discovery App — Feed UI Concept by Nasrin Akter on Dribbble
https://images.openai.com/static-rsc-4/QEuBx9O4kP5zc-ZHhT685PY08SLvKXOIyQHz5kw2GjNhYUIdFPTSMFP5MZRkN08q3WYhhzvdXNaSi4EOfVL_S2clThtu_woGqsh6kbu2nF5tcEvE6BjyHRtCHaJP_LkXJjLYNz34TFuSrZF4oUbx9USlyz7ZwpyU7fetmYnMeT8?purpose=inline

Grill & Crust Food Ordering App by Stanley Chidubem on Dribbble
https://images.openai.com/static-rsc-4/Yd7XtBPlFUB_nsz-tqB9BrzlF4J6EkhdIuDLDTFWABubQILrtdBiu8iIddxzoRnE9fQQwTejXlwNfogf5u25ZpqR_QASl7dt2tLBxS8fV6h3akfXVkQcpx1oE-hGatVQkG4BOAebw44cc_mvz9JnxGEK5wggGjWE-v8Ck-PoaxE?purpose=inline

Youthful, creative, and social. This would be especially good if your target audience is college students.

Option D — Retro Diner
#A82D36
#F5E5CC
#83B5AE
#E8B84F
#382C29

Design for dimensions: Digital Interfaces for Dave’s Cosmic Subs | by Bella Li | Medium
https://images.openai.com/static-rsc-4/RZqSqWhRoW_CQ63NYgB8p8CbCq_Tg--IrBfkVpXvfeDJqw52IYgUn37wSkygUNjzPQPqg9AfZc2yhlO38QhkqYkK2dWRtnktYHxj4pioug9MTlLFCLqcsfpc5IWDMbT71l4kSfQ_0axrVgHtEhWtkAXWTEZ8BNC6qjYO6pMyC5c?purpose=inline

Bold Wix Website Template for Restaurants, Cafe, Bakery, and Food Truck - Etsy Canada
https://images.openai.com/static-rsc-4/Kb3MVNzKbtskjz3F2uxQ6jPj5qX9S93CM5QuW-ZhsXkc6-Q9WPY1PT5E1KD_TIhviTXCDNxPbi-ul0di-BEYJLoEMt-Wl-k90gOhhyVZ20YAvi7xfs_gzgOPgr19zrFEY67UJerXjak-8CUTZFm9gvoRDXHUoPyhGSCOu-khqqs?purpose=inline

Crunchy American Diner :: Behance
https://images.openai.com/static-rsc-4/EYgUYExVp3MSE6S8hvvbFQqFAM8sFcHXTcOYbut79eMss2XMxKpkYtg81YiqdGxJxHVtgsSY2Kvyz42H5IE573PoBLdzgCSFZ9xBto-inoAPI-Day-PGw_a4o3uoq_18Vo9WpShN_y9jd-4sJZtV9FbhU49Vrw542LbUCopVXtM?purpose=inline

Nostalgic, memorable, and full of personality. You could incorporate checkerboard patterns and restaurant-inspired graphics.

2. How I would design Where2eat

I would personally choose Option A — Tomato & Butter Cream. Since your app focuses on group creation, sharing a code, and voting between five nearby restaurants, I would make the experience feel more like a fun group activity than a search engine.

where2eat.
Good food.
Better company.
Less debating, more eating.
Group name
Friday dinner crew
Neighborhood
University District, Seattle
Let's eat!
Already have a group?
Join with a code
Example homepage design concept

3. UI inspiration for different screens

Case Studies — studio pinto
https://images.openai.com/static-rsc-4/wqH9qHb6vFdJgNA9liQYEZyUbQQYkdXhy7SVcYDomujxDxWXJi8SGnZPyAI_HKGlZqDBiWyj4z-sXBprm3YHnd1NB25BRqT6a0xxcKvXV0aPC9GcASKOlLK3c23x4x8KnjYvS8hnD-B1VKRkdRF-z3MPgAHgDHpHu1iQFpM0mTI?purpose=inline

Restaurant selection
Large restaurant cards, cuisine tags, distance information, and clear voting buttons. Make it easy to compare all five options.

Browse thousands of Referral Screen images for design inspiration | Dribbble
https://images.openai.com/static-rsc-4/3PDipw0PDfZ1bEQ9sGbf2aUVQJfuXHG4MagKAwWV8ASalJbGLZXzim1_oFY6pJ5xVDbtf8xZmbb-m0mUcFxgDZqXeNJoskhnWF8CwBBdEoovaGoeD_t1-d5doxiyx1Q2PbLGaBm6ibBDQa29jfrzcgPgSpyLasMXPBtjTxBkSfQ?purpose=inline

Group lobby
Display the group name, member avatars, a large share code, and how many friends have voted.

Pop! - Sondages & Votes entre Amis | L'App de Choix de Groupe
https://images.openai.com/static-rsc-4/aGifk3oQfI0fhuBZdq-E0Op0pB9TrPKdJgQwY1eNaxZPs98h1DfKoCajJQvrjqU2Zqkdklq5WvznWIIzHmvXe1V-N22VEuwzyoUCvI8kjB4rSWfJBrSwh1rwcRxGzmO8I17xQMKEJxGfZHAsR9vNBhDakGNv0TMBlBTt1ay2pqQ?purpose=inline

Voting screen
Use rounded progress bars, selected states, and a simple voting progress indicator.

Red Hen: Find Local Farms Near You | Buy Fresh Meat, Eggs & Produce Direct
https://images.openai.com/static-rsc-4/umMyrCMuO99IaSvMQStEiUdZXAisUK6jEP6m5VJ4OnHyTFwpt9TTN38g1FCiS5nz1LXc01ed6wu9zSlCS5xV6DA5bxO7obql5_JMxQ45nTm4MbYUtRD13t08vsj8eEi9o-dm8a3YjxyzhbdVVnjtthg77k5hdmgMZ1e4tGAEGu8?purpose=inline

Final decision
A celebration screen with the winning restaurant, confetti, directions, and a "Vote again" option.

4. Typography

Headings — Bricolage Grotesque or Fraunces
Where are we eating?

Body text — DM Sans or Plus Jakarta Sans
Find nearby restaurants, invite your friends, and decide together.

Button language
Let's eat!
Join the table
Count me in
Pick a spot

5. Small details that could make your UI stand out

- Hand-drawn illustrations of pizza, noodles, burgers, and utensils.
- Rounded cards with subtle borders instead of heavy shadows.
- Playful loading messages like "Finding something delicious..."
- Food emoji avatars for group members.
- A little confetti animation when a restaurant wins.
- A tagline such as "End the 'I don't know, you pick' cycle."

For your HCDE 310 final presentation, I would prioritize consistent colors, typography, and button styles across all screens before adding complicated animations. A cohesive visual identity will make your functional prototype feel much more like a real product.