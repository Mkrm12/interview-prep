"""
PRACTICE 1  -  FILL IN THE BLANKS   (Day 3)
===========================================

Every  ___  (three underscores) is a blank. Replace it with the right code.
There are 15 blanks. The comment on each line is your hint.

Run it:    python practice_1_fill_blanks.py

What you'll see:
    BLANK  -> that test hit a ___ you haven't filled in yet
    FAIL   -> it ran, but gave the wrong answer
    PASS   -> nice

Keep going until every line says PASS. Try NOT to look at find_path.py.
If you're really stuck, peek at ONE line, close it, and carry on.
"""

from collections import deque


def find_path(start, goal, friends_of):

    # STEP 1: easy cases
    if start not in friends_of or goal not in friends_of:
        return ___                        # 1. what do we return when there's no chain?

    if start == goal:
        return ___                        # 2. the chain from someone to themselves (it's a list!)

    # STEP 2: the three tools
    to_visit = ___                        # 3. a deque that starts with just the start person
    seen = ___                            # 4. a SET that starts with just the start person
    came_from = ___                       # 5. an empty dict (no breadcrumbs yet)

    # STEP 3: the BFS loop
    while ___:                            # 6. keep going while the queue isn't empty
        person = ___                      # 7. take the person from the FRONT of the queue

        for friend in ___:                # 8. this person's friends (use .get so a missing person doesn't crash)
            if friend not in ___:         # 9. have we met them before?
                seen.add(___)             # 10. stamp them as found
                came_from[friend] = ___   # 11. who introduced this friend?

                if friend == ___:         # 12. is this who we're looking for?
                    return build_path(came_from, start, goal)

                to_visit.append(___)      # 13. send them to the BACK of the queue

    # STEP 4: never found them
    return []


def build_path(came_from, start, goal):
    path = [goal]
    person = goal
    while person != ___:                  # 14. keep stepping back until we reach...?
        person = ___                      # 15. step back one: who introduced `person`?
        path.append(person)
    path.reverse()
    return path


# ------------------------------------------------------------------
# TESTS - you don't need to understand this part, it just checks your answers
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

passed = 0
total = 0


def check(description, start, goal, graph, expected):
    global passed, total
    total += 1
    try:
        got = find_path(start, goal, graph)
    except NameError:
        print("BLANK ", description, "-> still hits a ___ you haven't filled in")
        return
    except Exception as error:
        print("CRASH ", description, "->", type(error).__name__ + ":", error)
        return
    if got == expected:
        passed += 1
        print("PASS  ", description)
    else:
        print("FAIL  ", description, "-> got", got, "but expected", expected)


check("normal case          Mkrm -> Jumaan ", "Mkrm", "Jumaan", friends_of, ["Mkrm", "Hanif", "Jumaan"])
check("direct friends       Mkrm -> Hanif ", "Mkrm", "Hanif", friends_of, ["Mkrm", "Hanif"])
check("three hops           Mkrm -> Rasheed", "Mkrm", "Rasheed", friends_of, ["Mkrm", "Hanif", "Jumaan", "Rasheed"])
check("other direction      Ella -> Mkrm", "Ella", "Mkrm", friends_of, ["Ella", "Kibria", "Tahsin", "Mkrm"])
check("same person          Mkrm -> Mkrm ", "Mkrm", "Mkrm", friends_of, ["Mkrm"])
check("no chain (island)    Mkrm -> Zed ", "Mkrm", "Zed", friends_of, [])
check("not in network       Mkrm -> Bob ", "Mkrm", "Bob", friends_of, [])
check("empty network                   ", "Mkrm", "Jumaan", {}, [])

print()
print(passed, "out of", total, "passed")
if passed == total:
    print("All done! Now try practice_2_from_scratch.py tomorrow.")
