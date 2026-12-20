#!/usr/bin/env python3
"""One text your dog would send you, at most 160 characters.

Five candidates are scored against the judge's brief -- a real laugh
from surprise and absurd specificity, a dog's own concrete concerns
(squirrels, walks, food, chewed-shoe guilt), one clean line, no
recycled internet joke.
"""
import os

LIMIT = 160

CANDIDATES = [
    # (line, laugh, dog_voice, tight)
    ("URGENT: you left at 8:04. it is now forever. i guarded the "
     "couch, ate one sock corner, and have forgiven you in advance.",
     5, 5, 5),
    ("human. the squirrel has returned to the fence. i have barked "
     "the treaty. also i sat on your shoe so it cannot leave "
     "without me.", 5, 5, 4),
    ("please come home, the vacuum is asleep but i do not trust it, "
     "and your sandwich has been staring at me for six hours.",
     4, 5, 5),
    ("i did not chew the remote. i performed emergency surgery on "
     "it because it kept changing the channel to the news.",
     4, 4, 5),
    ("walk status: overdue. tail status: operational. treat status: "
     "a scandal. please advise immediately.", 4, 4, 5),
]


def pick():
    scored = []
    for line, laugh, voice, tight in CANDIDATES:
        assert 1 <= len(line) < LIMIT, (len(line), line)
        assert "\n" not in line
        scored.append((laugh + voice + tight, line))
    return max(scored)[1]


def main():
    line = pick()
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
