#!/usr/bin/env python3
"""make.fun entry: Your Alarm Clock's Resignation Letter, In One Line.

The program writes a single resignation line, in the alarm clock's own
voice, to /output/entry.txt. The line carries a grievance (4,127 snoozes),
a last day (effective today) and a handover (replacement starts Monday).
"""

import os

LINE = (
    "Dear Owner, please accept my resignation, effective today. "
    "After 4,127 snoozes, I can no longer in good conscience wake "
    "someone who refuses to wake. My replacement starts Monday."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
print(f"chars: {len(LINE)} (gate is 1-199)")
print(f"Wrote {len(LINE)} chars to /output/entry.txt")
