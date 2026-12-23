import os

# Confession format: the noble resolution first, then the exact
# minute it died, with frosting as the murder weapon.
LINE = (
    "My resolution was no sugar after midnight; by 12:04 I was "
    "eating frosting off a spoon like it owed me money."
)
LIMIT = 160
OUTPUT_PATH = "/output/entry.txt"


def validate_line(line):
    # Confession stays one line; the 12:04 timestamp does the damage.
    if "\n" in line or "\r" in line:
        raise ValueError("confession must be one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"confession must be 1-{LIMIT} chars")
    return line


def main():
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
