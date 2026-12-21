"""Write the one-line dating profile this fridge would write.

The line is judged on the punchline first, then on specific, surprising
observations from inside the fridge, then on the appliance holding its
voice. So the profile opens like a profile ("Single, loyal..."), lets
the contents do the accusing, and lands on the one promise only a
fridge can make about a person who never throws anything away.
"""

import os

LINE = (
    "Single, loyal, and incapable of letting go — I hold three open "
    "mustards, a March yogurt, and a Tupperware neither of us will "
    "open; swipe right and you'll never be thrown away either."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
