import os

LINE = "Sorry the report is late: my out-of-office and Dave's have been politely replying to each other since Tuesday, and it felt rude to interrupt."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
