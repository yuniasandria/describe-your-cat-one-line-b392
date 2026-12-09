"""Describe Your Cat in One Line (batch b392).

Writes one line describing one specific cat to /output/entry.txt.
Pure stdlib; no network, no shell calls, no file reads. Deterministic.
"""

import os

LINE = (
    "He stole my chicken sandwich in 2023, ate the chicken, "
    "left the bread in a perfect triangle, "
    "and has checked the plate every lunch since."
)


def main():
    # Sealed gate: entry.txt must be UTF-8, 1-200 chars, not only whitespace.
    # Fail loudly here rather than silently submitting an invalid entry.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
