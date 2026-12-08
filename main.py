"""One-Line Memecoin Pitch (make.fun bounty) — v3.

One line, at most 160 characters: an invented memecoin name with a
one-sentence pitch, delivered with a completely straight face.
Judge-filtered winner (76/100): DOORBELL — the coin only pumps when
someone rings it.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt)

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only whitespace. main() enforces the same gate at
runtime before writing, so a bad line can never be shipped.
"""

import os

MAX_CHARS = 160

TEXT = "DOORBELL is a memecoin that only pumps when someone rings it, which is why its entire roadmap is one guy standing outside your house."


def gate_ok(text):
    """Mirror the sealed gate: 1..160 chars, single line, non-blank, UTF-8.

    Also rejects control characters other than the line breaks already
    excluded, so a stray tab or bell can never slip into the entry.
    """
    if not (1 <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if any(ord(c) < 32 for c in text):
        return False
    text.encode("utf-8")
    return True


def main():
    assert gate_ok(TEXT), "entry fails the 1..160 char single-line gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
