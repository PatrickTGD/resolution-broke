import os

# Confession format: the noble resolution first, then the exact
# minute it died, with frosting as the murder weapon.
LINE = (
    "My resolution was no sugar after midnight; by 12:04 I was "
    "eating frosting off a spoon like it owed me money."
)
LIMIT = 160


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"line must be 1-{LIMIT} chars, one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
