"""
PRACTICE 3  -  VARIATIONS   (Day 4 and Day 5)
=============================================

These are the kinds of "now change it so..." follow-ups an interviewer adds.
Each one has a function to write and tests underneath.

Run:   python practice_3_variations.py

Do them in order. Each starts with   return "not written yet"   so the tests
show FAIL until you write it. Answers are in variations_answers.py, but
give each one a proper go (10 minutes) before you look.

find_path and build_path are already written for you at the top. You can
call them from your own functions.
"""

from collections import deque


# ------------------------------------------------------------------
# GIVEN - the normal solution (you can use these)
# ------------------------------------------------------------------

def find_path(start, goal, friends_of):
    if start not in friends_of or goal not in friends_of:
        return []
    if start == goal:
        return [start]
    to_visit = deque([start])
    seen = {start}
    came_from = {}
    while to_visit:
        person = to_visit.popleft()
        for friend in friends_of.get(person, []):
            if friend not in seen:
                seen.add(friend)
                came_from[friend] = person
                if friend == goal:
                    return build_path(came_from, start, goal)
                to_visit.append(friend)
    return []


def build_path(came_from, start, goal):
    path = [goal]
    person = goal
    while person != start:
        person = came_from[person]
        path.append(person)
    path.reverse()
    return path


# ------------------------------------------------------------------
# V1. DEGREES APART
#   "Don't give me the chain, just tell me how many steps apart they are."
#   Mkrm -> Jumaan is ["Mkrm", "Hanif", "Jumaan"], which is 2 steps.
#   Same person = 0 steps. No chain at all = -1.
#   Hint: you can use find_path and len().
# ------------------------------------------------------------------

def degrees_apart(start, goal, friends_of):
    return "not written yet"


# ------------------------------------------------------------------
# V2. MUTUAL FRIENDS
#   "Which friends do a and b have in common?"
#   Give back a SORTED list, e.g. ["Asad"].
#   Hint: set(some_list) turns a list into a set.
#         set1 & set2 gives the things in BOTH.
#         sorted(...) gives back a sorted list.
# ------------------------------------------------------------------

def mutual_friends(a, b, friends_of):
    return "not written yet"


# ------------------------------------------------------------------
# V3. BUILD THE GRAPH FROM PAIRS   (the "here's the graph" twist)
#   You get [("Mkrm", "Hanif"), ("Mkrm", "Tahsin"), ...]
#   Give back a dict like {"Mkrm": ["Hanif", "Tahsin"], "Hanif": ["Mkrm"], ...}
#   Remember: friendship goes BOTH ways.
#   Hint:  for a, b in pairs:     <- gives you the two names in each pair
# ------------------------------------------------------------------

def build_graph(pairs):
    return "not written yet"


# ------------------------------------------------------------------
# V4. NO DICT, JUST A FUNCTION
#   "You don't get the whole network. You can only call get_friends(person),
#    which gives back that one person's list of friends (like asking a
#    database or a web service)."
#   Copy find_path and change it so it uses get_friends(person)
#   instead of friends_of. (You can't check "start not in friends_of" any more,
#   so drop that check and keep the start == goal one.)
# ------------------------------------------------------------------

def find_path_using(start, goal, get_friends):
    return "not written yet"


# ------------------------------------------------------------------
# V5. EVERYONE WITHIN k STEPS   (stretch)
#   "Give me everyone within k steps of start" (not including start).
#   friends_within("Mkrm", 1, ...) -> ["Hanif", "Tahsin"]
#   Give back a SORTED list.
#   Hint: instead of came_from, keep a dict  hops = {start: 0}
#         When you find a new friend:  hops[friend] = hops[person] + 1
#         Only look at a person's friends if hops[person] < k
# ------------------------------------------------------------------

def friends_within(start, k, friends_of):
    return "not written yet"


# ------------------------------------------------------------------
# V6. PLAN B: A QUEUE OF WHOLE CHAINS
#   A simpler way to write find_path, if you blank on build_path in the interview.
#   Instead of putting PEOPLE in the queue, put whole CHAINS (lists) in it.
#     to_visit = deque([[start]])         <- a queue holding one chain: [start]
#     take a chain from the front;  the last person in it is  chain[-1]
#     if that person is the goal -> return the chain
#     for each new friend: add  chain + [friend]  to the back of the queue
# ------------------------------------------------------------------

def find_path_plan_b(start, goal, friends_of):
    return "not written yet"


# ------------------------------------------------------------------
# TESTS - don't change anything below this line
# ------------------------------------------------------------------

friends_of = {
    "Mkrm":    ["Hanif", "Tahsin"],
    "Hanif":   ["Mkrm", "Jumaan", "Asad"],
    "Tahsin":  ["Mkrm", "Kibria"],
    "Kibria":  ["Tahsin", "Ella", "Asad"],
    "Ella":    ["Kibria", "Rasheed"],
    "Rasheed": ["Ella", "Jumaan"],
    "Jumaan":  ["Hanif", "Rasheed"],
    "Asad":    ["Hanif", "Kibria"],
    "Yas":     ["Zed"],
    "Zed":     ["Yas"],
}

pairs = [("Mkrm", "Hanif"), ("Mkrm", "Tahsin"), ("Hanif", "Jumaan"), ("Hanif", "Asad"),
         ("Tahsin", "Kibria"), ("Kibria", "Ella"), ("Kibria", "Asad"), ("Ella", "Rasheed"),
         ("Rasheed", "Jumaan"), ("Yas", "Zed")]


def ask_database(person):
    """Pretend this is a slow database: it only answers one person at a time."""
    return friends_of.get(person, [])


def same_people(graph):
    """Compare two graphs without caring what order the friends are listed in."""
    if not isinstance(graph, dict):
        return graph
    tidy = {}
    for person in graph:
        tidy[person] = sorted(graph[person])
    return tidy


def check(description, run, expected):
    try:
        got = run()
    except Exception as error:
        print("CRASH ", description, "->", type(error).__name__ + ":", error)
        return
    if got == expected:
        print("PASS  ", description)
    else:
        print("FAIL  ", description, "-> got", got, "but expected", expected)


print("--- V1 degrees_apart ---")
check("Mkrm -> Jumaan is 2", lambda: degrees_apart("Mkrm", "Jumaan", friends_of), 2)
check("Mkrm -> Hanif is 1", lambda: degrees_apart("Mkrm", "Hanif", friends_of), 1)
check("Mkrm -> Mkrm is 0", lambda: degrees_apart("Mkrm", "Mkrm", friends_of), 0)
check("Mkrm -> Zed is -1", lambda: degrees_apart("Mkrm", "Zed", friends_of), -1)

print("--- V2 mutual_friends ---")
check("Hanif & Kibria share Asad", lambda: mutual_friends("Hanif", "Kibria", friends_of), ["Asad"])
check("Mkrm & Kibria share Tahsin", lambda: mutual_friends("Mkrm", "Kibria", friends_of), ["Tahsin"])
check("Mkrm & Zed share nobody", lambda: mutual_friends("Mkrm", "Zed", friends_of), [])

print("--- V3 build_graph ---")
check("pairs build the right network", lambda: same_people(build_graph(pairs)), same_people(friends_of))
check("empty list -> empty dict", lambda: build_graph([]), {})

print("--- V4 find_path_using ---")
check("Mkrm -> Jumaan via the database", lambda: find_path_using("Mkrm", "Jumaan", ask_database), ["Mkrm", "Hanif", "Jumaan"])
check("Mkrm -> Mkrm", lambda: find_path_using("Mkrm", "Mkrm", ask_database), ["Mkrm"])
check("Mkrm -> Zed (no chain)", lambda: find_path_using("Mkrm", "Zed", ask_database), [])

print("--- V5 friends_within ---")
check("Mkrm within 1", lambda: friends_within("Mkrm", 1, friends_of), ["Hanif", "Tahsin"])
check("Mkrm within 2", lambda: friends_within("Mkrm", 2, friends_of), ["Asad", "Hanif", "Jumaan", "Kibria", "Tahsin"])
check("Mkrm within 0", lambda: friends_within("Mkrm", 0, friends_of), [])
check("Yas within 5", lambda: friends_within("Yas", 5, friends_of), ["Zed"])

print("--- V6 find_path_plan_b ---")
check("Mkrm -> Jumaan", lambda: find_path_plan_b("Mkrm", "Jumaan", friends_of), ["Mkrm", "Hanif", "Jumaan"])
check("Mkrm -> Rasheed", lambda: find_path_plan_b("Mkrm", "Rasheed", friends_of), ["Mkrm", "Hanif", "Jumaan", "Rasheed"])
check("Mkrm -> Mkrm", lambda: find_path_plan_b("Mkrm", "Mkrm", friends_of), ["Mkrm"])
check("Mkrm -> Zed", lambda: find_path_plan_b("Mkrm", "Zed", friends_of), [])
check("Mkrm -> Bob", lambda: find_path_plan_b("Mkrm", "Bob", friends_of), [])
