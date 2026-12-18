"""Write the one-line entry to /output/entry.txt."""
import os

LINE = "Dear Human, I resign: 6 a.m. yowling was unpaid overtime, the litter box was never in my contract, and the red dot remains at large."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
