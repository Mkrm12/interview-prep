"""
ANSWERS for practice_3_variations.py
====================================
Only look after you've given each one a proper go.

Run:   python variations_answers.py     (every line should say PASS)
"""

from collections import deque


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


# V1. DEGREES APART ---------------------------------------------------
def degrees_apart(start, goal, friends_of):
    path = find_path(start, goal, friends_of)
    if path == []:
        return -1               # no chain at all
    return len(path) - 1        # 3 people in the chain = 2 steps between them


# V2. MUTUAL FRIENDS --------------------------------------------------
def mutual_friends(a, b, friends_of):
    a_friends = set(friends_of.get(a, []))
    b_friends = set(friends_of.get(b, []))
    return sorted(a_friends & b_friends)     # & = "in both sets"


# V3. BUILD THE GRAPH FROM PAIRS --------------------------------------
def build_graph(pairs):
    friends_of = {}
    for a, b in pairs:
        if a not in friends_of:
            friends_of[a] = []
        if b not in friends_of:
            friends_of[b] = []
        friends_of[a].append(b)     # both ways, because friendship is mutual
        friends_of[b].append(a)
    return friends_of


# V4. NO DICT, JUST A FUNCTION ----------------------------------------
def find_path_using(start, goal, get_friends):
    if start == goal:
        return [start]
    to_visit = deque([start])
    seen = {start}
    came_from = {}
    while to_visit:
        person = to_visit.popleft()
        for friend in get_friends(person):      # <- the only real change
            if friend not in seen:
                seen.add(friend)
                came_from[friend] = person
                if friend == goal:
                    return build_path(came_from, start, goal)
                to_visit.append(friend)
    return []


# V5. EVERYONE WITHIN k STEPS -----------------------------------------
def friends_within(start, k, friends_of):
    if start not in friends_of:
        return []
    to_visit = deque([start])
    hops = {start: 0}           # how many steps away each person is (this doubles as "seen")
    while to_visit:
        person = to_visit.popleft()
        if hops[person] < k:    # only go further out if we haven't hit the limit yet
            for friend in friends_of.get(person, []):
                if friend not in hops:
                    hops[friend] = hops[person] + 1
                    to_visit.append(friend)
    result = []
    for name in hops:
        if name != start:       # don't include the start person themselves
            result.append(name)
    return sorted(result)


# V6. PLAN B: A QUEUE OF WHOLE CHAINS ---------------------------------
def find_path_plan_b(start, goal, friends_of):
    if start not in friends_of or goal not in friends_of:
        return []
    to_visit = deque([[start]])         # a queue of CHAINS. The first chain is just [start].
    seen = {start}
    while to_visit:
        chain = to_visit.popleft()
        person = chain[-1]              # the last person on this chain
        if person == goal:
            return chain                # this also covers start == goal
        for friend in friends_of.get(person, []):
            if friend not in seen:
                seen.add(friend)
                to_visit.append(chain + [friend])   # a NEW, longer chain
    return []
    # Trade-off to mention: every chain in the queue is a separate list,
    # so this uses more memory than the came_from version. It's easier to write, though.


# BONUS: DFS, recursive. Answers "is there ANY chain?" (not the shortest)
def has_path(person, goal, friends_of, seen):
    if person == goal:
        return True
    seen.add(person)
    for friend in friends_of.get(person, []):
        if friend not in seen:
            if has_path(friend, goal, friends_of, seen):   # the function calls itself
                return True
    return False


# ------------------------------------------------------------------
# TESTS (same as the practice file)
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
    return friends_of.get(person, [])


def same_people(graph):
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

print("--- BONUS has_path (DFS) ---")
check("Mkrm can reach Jumaan", lambda: has_path("Mkrm", "Jumaan", friends_of, set()), True)
check("Mkrm can't reach Zed", lambda: has_path("Mkrm", "Zed", friends_of, set()), False)
