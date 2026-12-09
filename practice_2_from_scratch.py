"""
PRACTICE 2  -  FROM SCRATCH   (Day 5, and again on Day 6)
=========================================================

Write find_path and build_path yourself, from a blank page.

Interview rules (the real thing will feel like this):
  * Set a 15-minute timer.
  * Don't look at find_path.py or the study guide.
  * Say what you're doing OUT LOUD as you type, as if someone's listening.
  * Try writing it in Notepad first (no colours, no autocomplete), because
    that's closer to the interview editor. Then paste it in here and run:

        python practice_2_from_scratch.py

The recipe, in plain English (cover it up if you want the hard mode):
  1. If start or goal isn't in friends_of     -> return []
  2. If start == goal                         -> return [start]
  3. Make a queue holding start, a seen set holding start, an empty came_from dict
  4. While the queue isn't empty:
       take the person at the front
       for each of their friends:
         if not seen: stamp them, write their breadcrumb,
                      if they're the goal -> return build_path(...)
                      otherwise put them at the back of the queue
  5. Queue empty and no goal                  -> return []

  build_path: start a list with goal, keep following came_from back to start,
              then reverse the list.
"""

from collections import deque


def find_path(start, goal, friends_of):
    # Write your code here. Delete the line below when you start.
    return "not written yet"


def build_path(came_from, start, goal):
    # Write your code here. Delete the line below when you start.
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

passed = 0
total = 0


def check(description, start, goal, graph, expected):
    global passed, total
    total += 1
    try:
        got = find_path(start, goal, graph)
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
