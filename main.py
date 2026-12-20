"""One line from a houseplant that has given up."""

import os

LINE = (
    "You snoozed my watering reminder for nine months, then bought a fern. "
    "Keep the fern. I have stopped leaning toward the light."
)


def main() -> None:
    # The gate accepts one UTF-8 line of 1 to 160 characters.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
