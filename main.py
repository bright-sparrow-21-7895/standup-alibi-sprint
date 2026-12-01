"""Standup Alibi Sprint: one original excuse, one breath.

Writes a single-sentence excuse for missing the morning
standup to /output/entry.txt: the lift stalls at 8:58 with
the CEO inside, and the nine trapped minutes turn into an
unscheduled performance review — the meeting that ate
the meeting, told exactly as a person would say it.
"""

import os

# The entry: one sentence, an excuse for missing standup.
ENTRY = "Sorry I missed standup \u2014 the lift stalled between floors at 8:58 with our CEO inside, who used the nine minutes to give me my performance review."

# The gate requires 1 to 180 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 180


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
