"""Write a one-line bathroom mirror note to /output/entry.txt.

The note pairs a specific, slightly embarrassing morning detail
(toothpaste on Sam's chin since 6:40) with a small act of care
(coffee left by the sink), so it reads like something a real
partner would actually stick on the mirror.
"""

from pathlib import Path

NOTE = (
    "Sam, you're beautiful — yes, even with toothpaste on your chin "
    "since 6:40. I left your coffee by the sink. Love you, sleepyhead."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()
