"""Write the one reply that ends a heated group chat.

The mechanism: a mock-official congratulation that makes replying
itself the punishment — the next person to type must perform the
whole argument aloud, in everyone's voice. Nobody wants to go next,
so the thread dies on the spot. The caps-lock kicker lands as its
own sentence for timing, and names the exact texture of a heated
thread everyone has lived through.
"""

import os

LINE = (
    "Congratulations—whoever replies next reads this whole thread "
    "aloud at dinner, in everyone's voice. Yes, even the caps-lock parts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
