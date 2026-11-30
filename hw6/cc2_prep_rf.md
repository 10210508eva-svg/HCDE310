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
