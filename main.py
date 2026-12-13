"""Write the one-line review of being human to /output/entry.txt.

Revision: "every update" over "firmware updates" keeps it human, and
the snooze-button closer lands as the third escalating complaint.
"""

import os

LINE = (
    "★★☆☆☆ Great graphics, terrible battery: needs eight hours offline "
    "daily, cries at every update, and still taps 'remind me tomorrow.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
