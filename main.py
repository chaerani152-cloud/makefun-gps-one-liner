"""Entry program for make.fun bounty: The GPS Has No Idea Where You Are
Writes the one-line entry to output/entry.txt
"""
from pathlib import Path
# Entry: a GPS that keeps recalculating while the driver is already lost in a field.
ENTRY = """Recalculating… recalculating… congratulations, you are now officially lost in a field with excellent signal."""
# Write the one-line entry to output/entry.txt so the bounty can grade it.
def main():
    out = Path(__file__).parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(str(out))
if __name__ == "__main__":
    main()
