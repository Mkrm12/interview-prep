"""
SHORTEST CHAIN OF FRIENDS  -  Breadth-First Search (BFS)
=========================================================

The question:
    You're given who is friends with who.
    Find the SHORTEST chain of friends that connects person A to person B.

    e.g.  Mkrm -> Hanif -> Jumaan   (Mkrm knows Hanif, Hanif knows Jumaan)

How to run this file (in the VS Code terminal):
    cd amazon
    python find_path.py
"""

from collections import deque   # deque = a queue: join at the back, leave from the front


# ============================================================
# THE MAIN SOLUTION
# ============================================================

def find_path(start, goal, friends_of):
    """
    start       -> the first person, e.g. "Mkrm"
    goal        -> the person we want to reach, e.g. "Jumaan"
    friends_of  -> a dict: each person -> a list of their friends

    Gives back the shortest chain as a list, e.g. ["Mkrm", "Hanif", "Jumaan"].
    Gives back [] (an empty list) if there is no chain.
    """

    # ---- STEP 1: deal with the easy cases first ----

    # If either person isn't in our network, there can't be a chain.
    if start not in friends_of or goal not in friends_of:
        return []

    # If start and goal are the same person, the chain is just them.
    if start == goal:
        return [start]

    # ---- STEP 2: set up our three tools ----

    to_visit = deque([start])   # QUEUE: people waiting to be checked. Starts with just `start`.
    seen = {start}              # SET:   everyone we've found so far, so nobody gets added twice.
    came_from = {}              # DICT:  breadcrumbs. came_from["Hanif"] = "Mkrm" means Mkrm introduced Hanif.

    # ---- STEP 3: check people in the order we found them ----

    while to_visit:                             # keep going while the queue isn't empty
        person = to_visit.popleft()             # take the person at the FRONT of the queue

        for friend in friends_of.get(person, []):   # look at each of their friends
            if friend not in seen:                  # only bother with people we haven't met yet
                seen.add(friend)                    # stamp them as "found"
                came_from[friend] = person          # remember who introduced them

                if friend == goal:                  # found who we're looking for!
                    return build_path(came_from, start, goal)

                to_visit.append(friend)             # not the goal, so they join the BACK of the queue

    # ---- STEP 4: the queue ran out and we never reached the goal ----
    return []


def build_path(came_from, start, goal):
    """
    Follow the breadcrumbs backwards from goal to start, then flip the list.

    e.g.  Jumaan came from Hanif, Hanif came from Mkrm
          -> we collect [Jumaan, Hanif, Mkrm]
          -> flip it    [Mkrm, Hanif, Jumaan]
    """
    path = [goal]
    person = goal
    while person != start:
        person = came_from[person]   # step back: who introduced this person?
        path.append(person)
    path.reverse()                   # we built it backwards, so flip it round
    return path


# ============================================================
# THE "NOW HERE'S THE GRAPH" TWIST
# Sometimes they give you friendships as a list of PAIRS instead of a dict:
#     [("Mkrm", "Hanif"), ("Mkrm", "Tahsin"), ...]
# You turn the pairs into a dict first, then run find_path as normal.
# ============================================================

def add_friendship(friends_of, a, b):
    """Add a friendship between a and b. Works on an existing dict too."""
    if a not in friends_of:
        friends_of[a] = []      # first time we've heard of a: give them an empty friends list
    if b not in friends_of:
        friends_of[b] = []
    friends_of[a].append(b)     # friendship goes both ways,
    friends_of[b].append(a)     # so add it to BOTH people's lists


def build_graph(pairs):
    """Turn a list of pairs like [("Mkrm", "Hanif"), ...] into a friends_of dict."""
    friends_of = {}
    for a, b in pairs:          # each pair holds two names: unpack them into a and b
        add_friendship(friends_of, a, b)
    return friends_of


# ============================================================
# TRY IT OUT
# ============================================================

friends_of = {
    "Mkrm":    ["Hanif", "Tahsin"],
    "Hanif":   ["Mkrm", "Jumaan", "Asad"],
    "Tahsin":  ["Mkrm", "Kibria"],
    "Kibria":  ["Tahsin", "Ella", "Asad"],
    "Ella":    ["Kibria", "Rasheed"],
    "Rasheed": ["Ella", "Jumaan"],
    "Jumaan":  ["Hanif", "Rasheed"],
    "Asad":    ["Hanif", "Kibria"],
    "Yas":     ["Zed"],            # Yas and Zed only know each other: an "island"
    "Zed":     ["Yas"],
}

print("Mkrm -> Jumaan :", find_path("Mkrm", "Jumaan", friends_of))
print("Mkrm -> Rasheed:", find_path("Mkrm", "Rasheed", friends_of))
print("Mkrm -> Zed :", find_path("Mkrm", "Zed", friends_of), "(no chain: Zed is on an island)")
print()


# ============================================================
# TESTS - each line says PASS or FAIL
# ============================================================

def check(description, got, expected):
    if got == expected:
        print("PASS ", description)
    else:
        print("FAIL ", description, "-> got", got, "but expected", expected)


print("--- find_path ---")
check("normal case",           find_path("Mkrm", "Jumaan", friends_of),  ["Mkrm", "Hanif", "Jumaan"])
check("direct friends",        find_path("Mkrm", "Hanif", friends_of),  ["Mkrm", "Hanif"])
check("three hops",            find_path("Mkrm", "Rasheed", friends_of), ["Mkrm", "Hanif", "Jumaan", "Rasheed"])
check("other direction",       find_path("Ella", "Mkrm", friends_of), ["Ella", "Kibria", "Tahsin", "Mkrm"])
check("same person",           find_path("Mkrm", "Mkrm", friends_of),  ["Mkrm"])
check("no chain (island)",     find_path("Mkrm", "Zed", friends_of),  [])
check("goal not in network",   find_path("Mkrm", "Bob", friends_of),  [])
check("start not in network",  find_path("Bob", "Mkrm", friends_of),  [])
check("empty network",         find_path("Mkrm", "Jumaan", {}),          [])

print("--- build_graph (the twist) ---")
pairs = [("Mkrm", "Hanif"), ("Mkrm", "Tahsin"), ("Hanif", "Jumaan"), ("Hanif", "Asad"),
         ("Tahsin", "Kibria"), ("Kibria", "Ella"), ("Kibria", "Asad"), ("Ella", "Rasheed"),
         ("Rasheed", "Jumaan"), ("Yas", "Zed")]
built = build_graph(pairs)
check("pairs build the same network", built, friends_of)
check("find_path works on it",        find_path("Mkrm", "Jumaan", built), ["Mkrm", "Hanif", "Jumaan"])

add_friendship(built, "Jumaan", "Yas")   # a NEW friendship joins the island to everyone else
check("new friendship connects Zed",  find_path("Mkrm", "Zed", built), ["Mkrm", "Hanif", "Jumaan", "Yas", "Zed"])
