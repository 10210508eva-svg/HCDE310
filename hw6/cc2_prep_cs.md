# CC2 prep: Charlene

## My function: the `join` route (`/group/<group_id>/join`, app.py lines 67–88)

### What it does
When a friend opens the group link, types their name and checks the cuisines they want, the form
sends that to the `join` route. The route loads all groups from `groups.json`, finds the group by its
code, checks that the friend gave a name and at least one cuisine, then adds them to that group's
members and saves the file. Then it sends them back to the group page, where their name now shows
under "Who's in."

**Where it is on our diagram:** the `/group/<group_id>/join` box near the bottom. The arrow coming
in from `group.html` carries `member_name` and the picked cuisines, the two-way arrow with
`groups.json` is "load → add member → save," and the arrow back to `group.html` is the redirect.

### What if...
- **The input is empty:** if the name is blank (or only spaces, since `.strip()` removes them) or no
  cuisine is checked, `if name == "" or len(picked) == 0` catches it (line 80). The friend goes back
  to the group page with "Add your name and pick at least one cuisine," and nothing is saved.
- **The API fails:** `join` doesn't call any API. It only uses `groups.json`. The APIs are only
  called in `/create`, when the group is made. If Overpass fails there, the leader sees "Couldn't
  load restaurants right now. Try again in a minute," and no group is created, so there's no link
  to join yet.
- **`groups.json` doesn't exist yet:** `load_groups()` checks with `os.path.exists` and returns an
  empty dictionary `{}` instead of crashing. Then `groups.get(group_id)` gives `None`, so the friend
  sees "This group link isn't valid. Ask your friend for a new one" (line 73).

### One change I could make by hand
**Stop the same name from joining twice.** Right now, if Eva clicks Join twice, she shows up twice.
I'd add a check after the empty-input check (after line 81):

```python
    for member in group["members"]:
        if member["name"].lower() == name.lower():
            return redirect(f"/group/{group_id}?message={name} already joined this group.")
```
It loops through the members already saved, and if the name matches (ignoring capital letters), it
goes back with a message instead of saving. Lines I'd touch: only new lines between 81 and 83 in
`app.py`; nothing else changes.

### Commit where this code last changed
https://github.com/10210508eva-svg/HCDE310/commit/9a77ae5539ab5b1fdcbe4c35be4f4d3aaf3b4689

## HW5 look-back

### One problem in the AI's app
When the API failed, the AI's app showed the raw error to the user, like "500 Server Error ... for
url: https://api.artic.edu/...". It was confusing and showed the API's address. I fixed it by
showing a friendly message instead, and found it by breaking the API URL on purpose.

Next time I'll test what happens when things fail, not just when they work, and check that
every message makes sense to a regular user.

### Does our project have the same kind of problem?
No. Every failure in Where2Eat shows a friendly message, like "We couldn't find 'Asdfgh'. Check the
spelling." The technical details only go to the terminal with `print()`, for us to see.