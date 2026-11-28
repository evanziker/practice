import json
import random
from pathlib import Path

# The last 10 picks are saved in this file so the script remembers them between runs
HISTORY_FILE = Path(__file__).with_name("recent_numbers.json")
HISTORY_SIZE = 10

# Load the recent picks (or start empty the first time)
if HISTORY_FILE.exists():
    recent = json.loads(HISTORY_FILE.read_text())
else:
    recent = []

# Only choose from numbers 1-50 that aren't in the recent list
choices = [n for n in range(1, 51) if n not in recent]
number = random.choice(choices)
print(f"Your random number is: {number}")

# Remember this pick, keeping only the newest 10
recent = (recent + [number])[-HISTORY_SIZE:]
HISTORY_FILE.write_text(json.dumps(recent))
