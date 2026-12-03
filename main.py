#!/usr/bin/env python3
"""Entry for make.fun's "Seven-Day Desk-Break Plan".

Writes one short text -- a day-by-day seven-day desk-break plan for
office workers, one routine per day of five minutes or less, no
equipment -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default ./output),
validating the output gate first: UTF-8 text, 1-1000 characters, not
only white space, no leading or trailing white space, no carriage
returns, no control characters, no U+2028/U+2029 line separators, no
U+0085 next-line character, no zero-width characters, no byte order
mark -- and the plan's content: exactly 7 day lines, each with its
clock time, the 20-20-20 eye rest and the breathing reset, plus
posture work somewhere in the plan. Deterministic: Python standard library only, no network, no
randomness, no clock. The written file is read back and verified byte
for byte against the validated plan.
"""

import os
import sys

PLAN = (
    "7-DAY DESK-BREAK PLAN \u2014 5 min/day, no equipment. 20-20-20 = look "
    "20 ft away, 20s. Breathe daily: in 4, out 6, \u00d74. Move slowly; "
    "stop if it hurts.\n"
    "Day 1 \u2014 Neck (10:30): chin tucks 5\u00d75s; ear-to-shoulder 20s; "
    "neck rolls 3/way; eyes 20-20-20; sit tall; breathe \u00d74.\n"
    "Day 2 \u2014 Eyes (11:00): 20-20-20, 20s; slow blinks \u00d710; eye "
    "circles 5/way; unclench jaw 20s; shoulder rolls 5/way; breathe \u00d74.\n"
    "Day 3 \u2014 Shoulders (14:00): shoulder rolls 5/way; shoulder-blade "
    "squeeze 5\u00d75s; chest opener 20s; eyes 20-20-20; sit tall; "
    "breathe \u00d74.\n"
    "Day 4 \u2014 Spine (15:00): chair twist 20s/side; cat-cow \u00d75 slow; "
    "chin tucks 5\u00d75s; eyes 20-20-20; breathe \u00d74.\n"
    "Day 5 \u2014 Wrists (10:30): wrist circles 5/way; finger spreads "
    "\u00d710; prayer stretch 20s; fist opens \u00d710; eyes 20-20-20; "
    "breathe \u00d74.\n"
    "Day 6 \u2014 Hips & legs (16:00): calf raises \u00d710 slow; hip "
    "circles 5/way; knee lifts 5/side; ankle circles 5/way; eyes "
    "20-20-20; breathe \u00d74.\n"
    "Day 7 \u2014 Full reset (15:30): best move from each day, 30s each; "
    "eyes 20-20-20; sit tall; breathe \u00d76."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """Raise ValueError unless text passes the bounty output gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text.startswith("\ufeff"):
        raise ValueError("entry must not start with a byte order mark")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")
    if "\r" in text:
        raise ValueError("entry must not contain carriage returns")
    if "\u2028" in text or "\u2029" in text:
        raise ValueError("entry must not contain U+2028 or U+2029")
    if "\u0085" in text:
        raise ValueError("entry must not contain U+0085 (next line)")
    for ch in text:
        if ch in "\u200b\u200c\u200d":
            raise ValueError("entry must not contain zero-width characters")
    for ch in text:
        if ch == "\n":
            continue
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError("entry must not contain control characters")
    for line in text.split("\n"):
        if line != line.strip():
            raise ValueError("entry lines must not have leading/trailing space")
    validate_content(text)


def validate_content(text):
    """Raise ValueError unless the plan covers the judge brief.

    Seven day lines, each with its clock time in the workday; every day
    carries the eye rest and the breathing reset; the plan as a whole
    carries posture work. A plan missing one of these would lose on the
    judge's first criterion, so the program refuses to write it.
    """
    lines = text.split("\n")
    days = [ln for ln in lines if ln.startswith("Day ")]
    if len(days) != 7:
        raise ValueError("plan must have exactly 7 day lines, got %d" % len(days))
    for i, ln in enumerate(days, start=1):
        if not ln.startswith("Day %d \u2014 " % i):
            raise ValueError("day line %d must start 'Day %d \u2014 '" % (i, i))
        if "(" not in ln or ")" not in ln:
            raise ValueError("day %d must name its time in the workday" % i)
        if "20-20-20" not in ln:
            raise ValueError("day %d must include the 20-20-20 eye rest" % i)
        if "breathe" not in ln:
            raise ValueError("day %d must include the breathing reset" % i)
    if "sit tall" not in text and "chin tucks" not in text:
        raise ValueError("plan must include posture work")


def main():
    validate(PLAN)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = PLAN.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        back = fh.read()
    if back != data:
        raise ValueError("entry.txt read-back does not match the validated plan")
    print(
        "wrote %s (%d characters, %d bytes)" % (path, len(PLAN), len(data))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
