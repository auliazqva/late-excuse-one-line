"""Write the funniest one-line excuse for being late to /output/entry.txt.

Workshop notes
--------------
Fourteen original candidates were drafted and scored by hand on the
judge's stated priorities: funny first, then human, original, and
dry / specific / surprising rather than a generic template.  Scores
below are (funny, human, original, dry-specific), each out of 10.
The program deterministically picks the highest weighted total, so
every run writes exactly the same single line.

The winner wins on specificity and escalation: a concrete ready-time,
a cat performing a legal land-grab on the shoes, and the deadpan
punchline that "visiting rights" only started at an exact minute.
It is a recognisably human morning told as a tiny court case.
"""

from pathlib import Path

# (line, funny, human, original, dry_specific)
CANDIDATES = [
    (
        "I was ready at eight, but my cat sat on my shoes and legally "
        "claimed them; visiting rights started at 8:47.",
        9, 9, 9, 10,
    ),
    (
        "Sorry, my toddler hid one shoe in the fridge beside the milk, "
        "apparently so it could chill before work.",
        9, 9, 8, 9,
    ),
    (
        "My alarm went off, I negotiated with it, and somehow I lost "
        "to an object with no lawyer.",
        8, 8, 8, 8,
    ),
    (
        "I left on time, then my brain remembered the stove, the door, "
        "and every embarrassing thing since 2014.",
        8, 10, 7, 8,
    ),
    (
        "Sorry, I tried to leave early, but my bed filed a formal "
        "objection and won on appeal.",
        8, 8, 7, 8,
    ),
    (
        "A spider was in the shower. We negotiated. It kept the "
        "shower, and I kept my dignity, mostly.",
        8, 8, 8, 7,
    ),
    (
        "I left, came back for my wallet, left again, came back for "
        "my dignity, and still could not find it.",
        8, 9, 7, 7,
    ),
    (
        "Sorry, I sat on the bed to put my shoes on and the bed won "
        "the custody battle.",
        8, 8, 7, 7,
    ),
    (
        "My GPS said twelve minutes, then gave me a scenic tour of "
        "every red light in the county.",
        7, 8, 6, 8,
    ),
    (
        "I put on one shoe, answered one text, and woke up in a "
        "documentary about my own bad choices.",
        8, 9, 7, 6,
    ),
    (
        "Sorry, my houseplant looked thirsty, I watered it, and then "
        "we both needed a moment.",
        7, 8, 8, 7,
    ),
    (
        "The bus came early, which felt personal, so I waited for "
        "the next one out of spite. Bad plan.",
        8, 8, 7, 6,
    ),
    (
        "I got up early, then spent twenty minutes staring into the "
        "fridge like it owed me answers.",
        7, 9, 6, 7,
    ),
    (
        "Sorry, I said 'quick shower' out loud, and apparently that "
        "summons a full life crisis.",
        7, 9, 6, 6,
    ),
]

# Funny counts most, then human, then original, then dry/specific.
WEIGHTS = (4, 3, 2, 2)


def pick() -> str:
    """Return the highest-scoring candidate; ties keep workshop order."""
    best_line = ""
    best_total = -1
    for line, *scores in CANDIDATES:
        total = sum(score * weight for score, weight in zip(scores, WEIGHTS))
        if total > best_total:
            best_line, best_total = line, total
    return best_line


def main() -> None:
    line = pick()
    # Gate: exactly one line of UTF-8 text, 1-120 characters,
    # not only white space.
    assert line.strip() == line
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 120, len(line)

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
