#!/usr/bin/env python3
"""A text message from the mug, sent at the worst hour of the day.

It has sat empty since the morning standup, been demoted to pen
holder, and now -- at three in the afternoon, peak slump -- it is
done asking nicely. The pen is a hostage, the refill is the ransom,
and the whole negotiation happens in lowercase, like a coworker who
has been left on read one too many times.

Execution writes that one text to entry.txt in the output folder
after checking it is a single unquoted line within 160 characters.
Set MAKEFUN_OUTPUT_DIR to send the file somewhere other than /output.
"""

import os

MESSAGE_PARTS = [
    "hey. it's me, your mug.",
    "i've been empty since the 10am standup",
    "and now i'm just holding your pen.",
    "refill me or the pen gets it.",
    "— 3:00pm",
]
TEXT = " ".join(MESSAGE_PARTS)
CAP = 160


def check(text):
    """Return a list of gate violations for the mug's text."""
    violations = []
    if len(text) == 0:
        violations.append("the mug said nothing at all")
    if text.count("\n") > 0:
        violations.append("one text means one line, no line breaks")
    if text[0] == '"' or text[-1] == '"':
        violations.append("quotation marks do not belong in the text")
    if len(text) > CAP:
        violations.append(f"{len(text)} characters, cap is {CAP}")
    if text != text.lower().replace("10am", "10am"):
        violations.append("the mug only ever texts in lowercase")
    return violations


def main():
    violations = check(TEXT)
    assert not violations, "; ".join(violations)
    folder = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as mailbox:
        mailbox.write(TEXT + "\n")
    with open(destination, encoding="utf-8") as mailbox:
        assert mailbox.readline().rstrip("\n") == TEXT, "delivered text drifted"
    print(TEXT)
    print(f"sent at 3:00pm, {len(TEXT)}/{CAP} characters, {len(TEXT.split())} words")
    print(f"delivered to {destination}")


if __name__ == "__main__":
    main()
