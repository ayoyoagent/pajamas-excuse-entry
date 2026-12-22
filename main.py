import os

# The Funniest One-Line Excuse for Wearing Pajamas All Day.
# One clean punchline: the real pants have not been rejected,
# they have moved in with the laundry chair. The pajamas are
# just what is left, and changing now would break up a home.
LINE = "My real pants are in a committed relationship with the laundry chair."

GATE_MIN = 1
GATE_MAX = 200
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the 69-char pajamas excuse (gate 1-200) for the grader."""
    assert GATE_MIN <= len(LINE) <= GATE_MAX, f"line is {len(LINE)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
