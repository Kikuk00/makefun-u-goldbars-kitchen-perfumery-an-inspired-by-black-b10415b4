import os

ENTRY = """BLACK COFFEE, NO SUGAR — inspired-by Black Opium, 30g EDP
Weigh (0.01g): black coffee CO2/absolute 1.45g, vanilla absolute 1.20g, jasmine absolute 0.50g, orange blossom absolute 0.40g, pear accord 0.20g, pink pepper oil 0.25g, patchouli oil 0.40g, cedarwood oil 0.50g, perfumer's alcohol 25.10g.
Coffee leads dark/bitter; vanilla rounds its edge — deep gourmand, never cafe/dessert. Pear+pink pepper flash first, florals soften, patchouli+cedar keep it woody.
Mix: warm sealed absolutes in warm water 5min. In amber glass add patchouli, cedar, vanilla, coffee; stir 1min. Add jasmine, orange blossom, then pear, pink pepper last. Pour alcohol in 3 parts, swirling each; cap tight.
Macerate cool/dark 4 weeks: shake daily week 1, then weekly. Chill 24h, filter if cloudy, bottle, cure 1 week.
Safety: patch-test 1 drop inner elbow 24h; stop if red/itchy. Check supplier/IFRA limits, avoid eyes/broken skin/flame; keep from children. Too sweet? Next batch vanilla -0.15g, coffee +0.10g."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
