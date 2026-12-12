"""Write the instant noodles' one-line Yelp review of their eater.

Two stars from inside the packet: the third one this week, boiled
at 2:17 a.m. in the unwashed mug, over an assignment due at nine.
Not dinner — an edible deadline extension, seasoning packet included.
"""

from pathlib import Path

LINE = (
    "★★☆☆☆ Third packet this week, boiled at 2:17 a.m. in the "
    "unwashed mug over an assignment due at nine — I'm not dinner, "
    "I'm an edible deadline extension."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE and LINE == LINE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
