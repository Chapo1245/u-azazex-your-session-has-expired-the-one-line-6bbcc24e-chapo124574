"""make.fun entry: Your Session Has Expired — the one-line version that hurts.

Writes one line (<=199 chars) to /output/entry.txt: the expired-session
notice rewritten so the punchline lands on the final words.
Stdlib only.
"""

import os

LINE = "Your session has expired, please log in again. The six-digit code we just texted you is still valid \u2014 for the session that just died."

assert "\n" not in LINE and 1 <= len(LINE) <= 199, "entry must be one line of 1-199 chars"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
