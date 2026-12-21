import os

LINE = (
    "CORRECTION: Dale, 37, is not engaged. He adopted a dog named Brenda. "
    "Please redirect all congratulations to Brenda. "
    "She met the family Sunday. We have her approval. Love, Grandpa"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
