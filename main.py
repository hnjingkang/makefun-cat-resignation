"""Cat resignation one-liner entry for make.fun."""
from pathlib import Path

ENTRY = (
    "Dear Human, I resign: 6 a.m. yowling was unpaid overtime, "
    "the litter box was never in my contract, "
    "and the red dot remains at large."
)


def write_entry() -> None:
    assert len(ENTRY.split()) <= 25, "entry must stay within 25 words"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
