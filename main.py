import os

LINE = (
    "Microwave frozen berries 60s till jammy; spoon over Greek yogurt "
    "swirled with peanut butter & honey, add granola & flaky salt — "
    "warm-cold, creamy-crunchy, 28g protein in 4 min."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
