import os

LINE = "Relax, I only dropped the prod database \u2014 I kept a screenshot of the schema, so we can rebuild it from memory."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
