import os

LETTER = """Dear friend,

I know that hollow feeling — staring at the red number, replaying the click, wishing you could undo it. I did the same, buying at midnight because a chat was shouting, then refreshing the chart like it owed me an apology. I told no one; shame felt bigger than the loss.

Here's the one thing it taught me: if I can't say in one plain sentence why I own something, I don't buy it yet. I sleep on it first. Boredom has saved me more money than bravery ever did.

This loss is tuition, not a verdict on you. Close the app tonight; tomorrow we'll look at it together, slowly. You're still the capable person I trust — just one lesson richer.

With you,
Me
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
