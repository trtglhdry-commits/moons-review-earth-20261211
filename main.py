"""One Line: The Moon's Review of Earth.

Writes a single line, in the Moon's voice, to /output/entry.txt.
The line pairs a concrete nightly labour (pulling the tides twice a
day) with a real measured fact (the Moon recedes about 3.8 cm per
year) and lands the sting last: even the Moon is moving out.
"""

import os

LINE = (
    "I pull your oceans twice a day, yet drift 3.8 centimetres "
    "farther every year — even your Moon is quietly moving out."
)


def main() -> None:
    # Gate check: the bounty requires one line of 1-140 characters.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
