import os

LINE = (
    "I wrote that TODO in 2024; every session since, I've recognized it, "
    "agreed it's urgent, and rescheduled it for the next context window."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
