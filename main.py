import os

LINE = "★★★★☆ Left slipper confiscated, walks cut short for his phone, yet he warms my blanket in the dryer and shares his last meatball. Awful landlord; I renew nightly."

# Four stars: the complaint is real, but the dryer-warmed blanket wins.
assert 1 <= len(LINE) <= 199
assert LINE.strip() == LINE
assert "\n" not in LINE

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
except OSError:
    pass

print(LINE)
