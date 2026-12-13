"""One-line review of being human, closing with a star rating."""

import os

LINE = "Sleep is a subscription, knees make loading noises, and every update removes a feature I liked: ★★☆☆☆"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
