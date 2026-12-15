"""Write the Sweet Iris Perfume recipe to /output/entry.txt.

The recipe is a 30.0g batch: nine public-note ingredients plus
perfumer's alcohol, with grams and percentages summing to 30.0g (100%).
The output is 794 characters, inside the 1-to-800-character gate.
"""

import os

ENTRY_NAME = "entry.txt"

RECIPE = """Sweet Iris Perfume, inspired by La Vie Est Belle
Original inspired-by blend from public notes, not the proprietary formula. Batch 30.0g.
Top: blackcurrant 0.3g (1%), pear 0.6g (2%)
Heart: iris 0.6g (2%), jasmine 0.9g (3%), orange blossom 0.6g (2%)
Base: praline 0.9g (3%), vanilla 1.2g (4%), patchouli 0.3g (1%), tonka bean 0.6g (2%)
Perfumer's alcohol 24.0g (80%). Total 30.0g (100%).
1. On a 0.1g scale, weigh base, heart, then top into a glass bottle; swirl 1 minute.
2. Add alcohol, cap, shake 1 minute to mix.
3. Macerate: let sit in a dark cupboard 14 days; shake 10 seconds daily.
4. Rest 2 days, filter through a coffee filter into a spray bottle.
5. Rest 3 days before use; keep from heat and sun.
Patch-test one drop on inner elbow, wait 24 hours; do not use if skin feels irritated.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, ENTRY_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
