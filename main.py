"""Write the 2027 chaos forecast entry to /output/entry.txt."""

import os

# One line, at most 140 characters: the kit gate rejects anything longer,
# so the forecast is kept short enough that even the trailing newline fits.
FORECAST = (
    "In 2027 the bus fare doubles overnight, so commuters walk the last "
    "five miles and the ticket machines stand empty, blinking."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORECAST + "\n")


if __name__ == "__main__":
    main()
