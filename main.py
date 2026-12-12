"""Writes the letter entry to /output/entry.txt (stdout as fallback)."""
import os

LETTER = (
    "Hey. I know that sick, quiet feeling after the first bad trade — "
    "not just the money, but wondering how you missed what looks obvious "
    "now. I have stared at that red screen too, like it owed me an apology.\n\n"
    "The one lesson that actually helped me: decide what a mistake may cost "
    "before you make it. Small size, a reason written down, an exit planned "
    "while you are calm. Then a loss is tuition, not a verdict on you.\n\n"
    "You are not behind, and you are not foolish. Everyone here pays for "
    "this information somehow; you just paid early. Rest, write down what "
    "happened, and come back smaller and clearer. I will be here."
)


def main() -> None:
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LETTER + "\n")
    else:
        print(LETTER)


if __name__ == "__main__":
    main()
