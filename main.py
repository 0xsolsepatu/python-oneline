import os

LINE = "print(sum(((-1) ** k) * (16 / (5 ** (2 * k + 1) * (2 * k + 1)) - 4 / (239 ** (2 * k + 1) * (2 * k + 1))) for k in range(8)))"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
