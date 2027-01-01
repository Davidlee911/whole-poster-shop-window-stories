import os

ENTRY = """1. THE LAUNDRY
Poster: "WASH, DRY, FOLD - SAME DAY"
It sells clean shirts by tonight.
It actually says: bring us the week you could not carry. The owner folds a stranger's baby clothes last, slowly, as if returning them to a drawer she once knew.

2. THE KEY SHOP
Poster: "KEYS CUT WHILE YOU WAIT"
It sells copies of metal, two minutes each.
It actually says: someone is locked out of somewhere they belong. A man tests his new key on air, turning nothing, then holds it a moment longer than metal needs.

3. THE NOODLE BAR
Poster: "HOT SOUP. NO QUESTIONS."
It sells broth, noodles, and a stool by the window.
It actually says: sit down; you do not have to explain the day. The cook adds an egg to the bowl of the girl who counts her coins twice, and she pretends not to notice.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
