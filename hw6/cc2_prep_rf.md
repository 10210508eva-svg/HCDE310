# CC2 prep


## Part 1: My code, the `/create` route (`hw6/app.py`, lines 16–47)


### What it does
When you enter the page, you can enter your group name and a neighborhood, after you click create group. It will check if your input are valid. it will return back to home.html if anyp part is invalid. This neighborhood will ocnnect to our API nominatim. It will turn it into a loaction and then sent it to our another api Overpass to give 20 nearest restaurants. It saves this new group with those restaurants in groups .json file uder a rabdom 6 charactor code and let user able to sshare it out. Ar rhe same time they also generate the cusine those 20 restaruatn ahhve and make user can select what they want.


### What happens if...
- Input is empty: It will redirect to home page and have the note "Please add a group name and a neighborhood." Nothing is saved and no API is called.
- The api fails: If nominatim fails, eitehr when api didn't answer or when the result lists are empty, it will be redirecct to home page with message " We couldn't find '...' check the spelling". If overpass fails, our ask_overpass ask three serverd onr after another. If none answer, we will show ""Couldn't load restaurants right now. Try again in a minute." If there really don't have any restarant found in overpass, we will show "No restaurants found near ...".
- json file doesn't exist yet: load_groups() check and return empty dectionary. THe new group is add to save group where create the files. There won't have crash.


### One small change I could make by hand
I add a status field to every new group. I will be helpful because we can know whether people are still joining voting or they are done voting.
```python
    groups[group_id] = {
        "name": group_name,
        "neighborhood": location["name"],
        "lat": location["lat"],
        "lon": location["lon"],
        "status": "joining",          
        # joining -> voting -> done
        "restaurants": restaurants,
        "members": [],
    }
```
I change the line in app.py line 37-44

Commit link 
https://github.com/10210508eva-svg/HCDE310/commit/9a77ae5539ab5b1fdcbe4c35be4f4d3aaf3b4689#diff-894f72678f5f0f950a0652de3cd7668fb246342214de9d22ab4e2a3e518503e2 ("HW6: create group, save to groups.json, group page, join")

## Part 2: Looking back at HW5

### One problem in the AI's app

**How I'd spot it next time:**

### Does our project have the same kind of problem?
In the AI's HW5 app.py (line 20), the code used except Exception, which catches every error, not just "the API didn't answer". So when there was a bug in our own code, the app still showed "Unable to connect to the API". That message was wrong, and it hid the real bug from us. The app looked like it worked, but the error message was lying. I changed it to except requests.exceptions.RequestException, and tested it by putting a broken URL in api.py.

**But we have the opposite version of the problem: places where we don't catch an error we
should.**

- Search the code for except Exception or a bare `except: ` and ask "what exact error am I expecting here?" If I can't name it, the except is too broad. 
- Test two different failures: break the API (a wrong URL) and break my own code. If both show the same friendly message, the `except` is hiding bugs.

### Does our project have the same kind of problem?
Not really. In `places.py` and `restaurants.py`  we catch only `requests.RequestException`, the "the network/API failed" errors, so a typo in our own code still shows up as a real error instead of a fake "try again later" message.

**But we have the opposite version of the problem: places where we don't catch an error we
should.**
- `places.py` line 41: `r.json()` is outside the `try`. If Nominatim answers with status 200 but
  the text isn't JSON (like an error page), the app crashes instead of showing "We couldn't find...".
  (In `restaurants.py` it's fine, because `r.json()` on line 21 is inside the `try`.)
- `storage.py` line 15: an empty or broken `groups.json` crashes every page (I tested it: 500 error).

So the lesson from HW5 goes both ways: catch the specific error you expect, and make sure every
risky line (API calls, `.json()`, reading files) is actually inside the `try`.