"""Madam Moiselle DIY recreation, variant B: citrus top, floral heart,
warm base; rested four weeks in the dark, then filtered. Patch-test 24h."""
import os

TEXT = "DIY Madam Moiselle: 30ml alcohol; top 5 orange, 4 mandarin, 3 bergamot, 2 orange blossom; heart 3 Turkish rose, 3 jasmine, 2 ylang ylang, 2 mimosa; base 2 patchouli, 2 white musk, 2 vanilla, 1 vetiver, 1 tonka, 1 opoponax. Rest 4 wks dark, filter. Patch test 24h."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
