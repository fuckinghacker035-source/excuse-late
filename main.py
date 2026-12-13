import os

REASON = "Sorry I'm late. I got here at 8, saw the empty parking lot, assumed I'd been fired, and went for pancakes."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(REASON)
