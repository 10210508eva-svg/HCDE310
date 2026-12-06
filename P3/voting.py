# voting.py: the voting logic (no Flask, no APIs, just lists and dictionaries)
# 1. cuisine_picks() and top_cuisines(): which cuisines did the group pick most?
# 2. pick_options(): the 5 closest restaurants with the top 3 cuisines
# 3. count_votes() and find_winner(): who won?

TOP = 3        # how many cuisines we keep
OPTIONS = 5    # how many restaurants people vote on


def cuisine_picks(members):
    """Takes the members. Returns how many people picked each cuisine,
    most picked first, e.g. [("thai", 3), ("chinese", 2)]."""
    picks = {}
    for member in members:
        for c in member["cuisines"]:
            picks[c] = picks.get(c, 0) + 1
    return sorted(picks.items(), key=lambda item: item[1], reverse=True)


def top_cuisines(members, restaurants):
    """Takes the members and the saved restaurants.
    Returns the 3 cuisines picked most, e.g. ["thai", "chinese", "korean"]."""
    picks = dict(cuisine_picks(members))

    # Count how many nearby restaurants have each cuisine (used to break ties)
    nearby = {}
    for r in restaurants:
        for c in r["cuisines"]:
            nearby[c] = nearby.get(c, 0) + 1

    # Sort: most picks first; if two cuisines tie, the one with more restaurants nearby wins
    def score(cuisine):
        return (picks[cuisine], nearby.get(cuisine, 0))

    ranked = sorted(picks, key=score, reverse=True)
    return ranked[:TOP]


def pick_options(restaurants, cuisines):
    """Takes the saved restaurants (already closest first) and the top cuisines.
    Returns up to 5 restaurants that serve at least one of those cuisines."""
    options = []
    for r in restaurants:
        for c in r["cuisines"]:
            if c in cuisines:
                options.append(r)
                break                 # one match is enough; don't add the same place twice
        if len(options) == OPTIONS:
            break
    return options


def count_votes(votes):
    """Takes the votes, e.g. [{"member": "Eva", "restaurant_id": 123}, ...].
    Returns {restaurant_id: number of votes}."""
    counts = {}
    for vote in votes:
        rid = vote["restaurant_id"]
        counts[rid] = counts.get(rid, 0) + 1
    return counts


def find_winner(options, votes):
    """Returns the restaurant with the most votes, or None if nobody voted.
    A tie goes to the closer restaurant (options are already closest first)."""
    counts = count_votes(votes)
    winner = None
    best = 0
    for r in options:
        if counts.get(r["id"], 0) > best:        # "best so far" pattern
            winner = r
            best = counts[r["id"]]
    return winner


def ranked_options(options, votes):
    """Returns the options sorted by votes (most first), each with its vote count,
    e.g. [(restaurant, 3), (restaurant, 1), ...]. Ties stay closest first."""
    counts = count_votes(votes)
    pairs = []
    for r in options:
        pairs.append((r, counts.get(r["id"], 0)))
    return sorted(pairs, key=lambda pair: pair[1], reverse=True)
