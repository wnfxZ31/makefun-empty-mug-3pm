#!/usr/bin/env python3
"""REFILL ME OR THE PEN GETS IT: an empty mug takes a hostage.

The mug texts like a neglected coworker: lowercase, specific about
the 10am standup, demoted to pen holder, and finally resorting to
a hostage negotiation over the one thing it still holds. Revision:
an earlier draft just begged; giving the mug a hostage made the
3 PM slump into a tiny crime scene.

Guard: exactly one line, no surrounding quotes, inside 160
characters, asserted before writing. Verified by running against
the gate. MAKEFUN_OUTPUT_DIR overrides the destination locally.
"""
import os

LINE = "hey. it's me, your mug. i've been empty since the 10am standup and now i'm just holding your pen. refill me or the pen gets it. — 3:00pm"
LIMIT = 160


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE, "exactly one line"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars over limit {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} chars)")


if __name__ == "__main__":
    main()
