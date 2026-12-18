import os
os.makedirs("/output", exist_ok=True)
line = "Dear Human, I resign: the 6 a.m. yowling was unpaid overtime, the litter box was never in my contract, and the red dot remains at large."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
