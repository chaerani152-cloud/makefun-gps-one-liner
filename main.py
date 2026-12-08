"""Entry program for make.fun bounty: The GPS Has No Idea Where You Are
Writes the one-line entry to output/entry.txt
"""
from pathlib import Path
# GPS keeps recalculating while the driver is lost in a field with excellent signal.
# Entry: one-line joke about a GPS that keeps recalculating while lost.
ENTRY = """Recalculating… recalculating… congratulations, you are now officially lost in a field with excellent signal."""


def main():
    out = Path(__file__).parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(str(out))


if __name__ == "__main__":
    main()
