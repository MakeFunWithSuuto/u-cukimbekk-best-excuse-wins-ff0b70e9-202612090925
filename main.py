import os

LINE = "I'd have sent it Friday, but you thanked me in advance, and I've never handled unearned gratitude well."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
