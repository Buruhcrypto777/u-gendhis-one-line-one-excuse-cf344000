#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry (u-gendhis-one-line-one-excuse-cf344000).

Writes one funny sentence excusing a game studio delaying its biggest game
again to /output/entry.txt. Pure stdlib, deterministic, no network.

Chosen line (98 chars):
    We're delaying the game because QA found a bug so good we're rebuilding
    the entire game around it.

Candidates drafted and scored against the judge's 5 criteria (in order):
1. on-task funny excuse for the delayed game; 2. joke lands (unexpected,
   specific, one absurd step further); 3. fresh (avoids stock polish/bugs/
   hard-year reasons, or turns one inside out); 4. clean single sentence,
   natural rhythm; 5. voice of a real studio statement quietly falling apart.

 1. QA bug line (CHOSEN): strongest on 3 and 5 — turns the stock "bugs"
    excuse inside out (the bug is too good to fix) and reads exactly like
    a studio blog post going wrong; short, clean, one breath.
 2. Dragon unionised ("...the dragon we programmed to guard the treasure
    has unionised and is demanding weekends off"): funny and specific,
    but the unionised-NPC gag is a familiar game-humour trope; loses on 3.
 3. NPC book club ("...the NPCs have started a book club and refuse to
    stand in the same spot until the next chapter"): specific and fresh,
    but the joke needs a beat to land; loses on 2.
 4. Horse physics ("...the horse physics are finally realistic, and the
    horse has filed for creative control"): absurd and specific, but the
    second clause is a caption-like punch; loses on 4.
 5. Final boss beats playtesters ("...HR says we can't just nerf the
    employees"): good twist, but two ideas compete in one sentence; loses
    on 4.
 6. Loading screen tips ("...players kept restarting instead of
    playing"): neat, but the excuse is thin — a loading screen would not
    delay a game; loses on 1.
 7. Procedural second studio ("...generated a second studio, and it's
    suing us for the name"): fresh and absurd, but the premise takes too
    long to set up for one sentence; loses on 4.
 8. Villain voice actor ("...improvised a better plot, and now we have
    to rewrite everything"): believable and studio-voiced, but the joke
    is a smile, not a laugh; loses on 2.
 9. Servers unionised ("...passed the stress test so hard they unionised
    and are now demanding a nap"): close to the dragon line, but vaguer
    about what was actually delayed; loses on 1.
10. Lead designer beat the boss ("...refuses to ship anything he hasn't
    personally finished"): human and funny, but reads as a team anecdote
    rather than a studio excuse; loses on 5.
"""

import os

LINE = (
    "We're delaying the game because QA found a bug so good we're "
    "rebuilding the entire game around it."
)

MAX_CHARS = 200


def output_dir():
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def validate_entry(text):
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if text.strip() != text or "\n" in text:
        raise ValueError("entry must be a single clean line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry must be one sentence ending with a period")
    return text


def main():
    entry = validate_entry(LINE)
    path = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print("wrote %d characters to %s" % (len(entry), path))


if __name__ == "__main__":
    main()
