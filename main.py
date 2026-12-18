import os

ENTRY = """Midnight Coffee, White Flowers (30 g, inspired by Black Opium)
Weigh on a 0.1 g scale into a clean glass bottle:
Top: pear accord 0.5 g, pink pepper oil 0.2 g.
Heart: jasmine absolute 0.7 g, orange blossom absolute 0.7 g.
Base: coffee absolute 0.9 g, vanilla absolute 0.9 g, patchouli oil 0.4 g, cedarwood oil 0.2 g.
Concentrate 4.5 g. Add perfumer's alcohol (96% ethanol) 25.5 g; total 30 g, about 15% perfume.
1) Warm thick coffee/vanilla absolutes in lukewarm water until pourable. 2) Add base, then heart, then top; swirl 1 minute. 3) Add alcohol, cap, shake gently. 4) Macerate 14 days in a dark, cool place, shaking daily for the first week. 5) Rest 2 more days, filter through a coffee filter if cloudy, then bottle in a spray.
Patch test first: 1 spray on inner elbow, wait 24 hours; do not use if red, itchy or sore. Avoid eyes, broken skin and flames; keep away from children. Coffee-vanilla leads, white flowers lift it, pear and pepper sparkle on top.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
