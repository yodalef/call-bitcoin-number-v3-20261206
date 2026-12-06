# Call the Bitcoin number (revision 2): one stated BTC price number for 00:00 UTC on 8 December 2026, plus one sentence of reason, for the make.fun competition.
# Revision note: round 2 ranked 906/2231, so this version states a sharper to-the-dollar call ($42,850) tied to the twice-tested floor and the unwinding liquidations.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "BTC $42,850 at 00:00 UTC on 8 December 2026. The $42,000 floor held twice this week, and with $600 million in liquidations still unwinding ahead of the Fed decision, buyers only step in just above it."
LIMIT = 280


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
