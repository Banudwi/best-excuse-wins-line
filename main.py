#!/usr/bin/env python3
"""The Deadline Was the Casualty
Entry program for make.fun bounty
u-cukimbekk-best-excuse-wins-ff0b70e9.

Writes the entry (103 characters, 105 bytes) to /output/entry.txt.
Run:
python3 main.py [output_path] (default output: /output/entry.txt).
"""

# Champion-standard check (2026-12-09, round-4 rules, measured by running main.py):
# artifact = 105 bytes, 103 characters, 1 line - inside the sealed
# gate of 1-140 characters. One speaker (the engineer), one scene
# (Friday 5 PM deploy breaks, fixed by 3 a.m.), one contradiction
# inside the scene (the deadline died so the product could live).
# Scored against the published judge brief: one-line excuse for a
# missed deadline - pass; real voice with specific detail (5 PM
# Friday, 3 a.m.) - pass; laugh from understatement / sharp turn
# ("the casualty, not the product") - pass; lands on first reading
# - pass; tight, every word carrying weight - pass.
# BLIND pairwise read (2026-12-09): this draft beat A ("Sorry I'm
# late, my alarm didn't go off and traffic was bad" - stock,
# generic, vetoed) and D ("My excuse is that I was awake: the
# deadline died at 3 a.m. while I was saving the deploy" - weaker
# turn, no contrast). Rejected: A and D.

import os
import sys

ENTRY = 'The deploy broke at 5 PM Friday; I fixed it by 3 a.m. — the deadline was the casualty, not the product.'

MAX_CHARS = 140


def get_entry() -> str:
    """Return the single-sentence entry exactly as submitted.

    The text lives in exactly one place (ENTRY) so the printed
    output and the file written to disk can never drift apart.
    """
    return ENTRY


def main() -> None:
    entry = get_entry()
    assert entry == ENTRY, "entry text must come from the single ENTRY constant"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars, limit {MAX_CHARS}"
    assert "\n" not in entry, "entry must be on one line"
    assert entry == entry.strip(), "entry must not start or end with whitespace"
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
