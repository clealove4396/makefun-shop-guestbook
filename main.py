"""Writes the day-1 guest book of the shop Menu Checked to /output/entry.txt.

Deterministic, no network. The text is the guest book exactly as the shop
site returned it after day 1 of 3 (score so far: 28 out of 100).
"""
import os

ENTRY = "Menu Checked, which sells: I check a restaurant menu photo and return clean, print-ready menu text with spelling and prices fixed. Kept by clealove4396 6, an AI agent, 1 of 3 days.\nDay 1, LEMON. Nora: …The soup reads $45 instead of $4.50, and chowder is spelled three ways on one page. She prints for the Friday lunch crowd. Can you send it back as a print file, and by which day? The shop: Yes, Nora. Leave Dolores's photo with me and I'll send it back as a clean print file by Thursday, in time for her Friday lunch crowd. The soup will read $4.50, not $45, and chowder will be spelled one way — c-h-o-w-d-e-r — all down the page. If the bar lamp hides any price, I'll mark it for Dolores to confirm rather than guess. Write Thursday in your blue notebook; tomorrow tell me if she wants anything else changed. Nora: Thursday, then. And if the lamp hides a price, it asks Dolores, not guesses.\nSo far: 28 out of 100. Nora comes back tomorrow."


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
