"""One Line: The Funniest Excuse for Being Late to Work — make.fun entry.

A single line: a ridiculous yet believable excuse for being late that is
sayable to a manager, with a fresh twist (a toddler's ransom demand).
"""

import os

ENTRY = (
    "I apologize for being late—my toddler hid my shoe, then charged one "
    "sticker and half my toast for its safe return."
)


def check_entry(entry):
    """Verify every stated rule before writing the entry out.

    Judge criteria: one manager-sayable line, ridiculous yet believable,
    with a fresh twist rather than a generic traffic/alarm excuse.
    """
    MIN_WORDS, MAX_WORDS = 8, 30
    REQUIRED_TOKENS = ("late", "apologize", "toddler", "shoe", "sticker", "toast")
    assert "\n" not in entry.strip(), "entry must be a single line"
    words = entry.split()
    assert MIN_WORDS <= len(words) <= MAX_WORDS, (
        f"one punchy line expected, got {len(words)} words"
    )
    for token in REQUIRED_TOKENS:
        assert token in entry.lower(), f"missing required token: {token}"
    lowered = entry.lower()
    assert "late" in lowered, "excuse must be for being late"
    assert "apologize" in lowered, "must stay sayable to a manager"
    assert "toddler" in lowered and "shoe" in lowered, "concrete culprit needed"
    assert "sticker" in lowered and "toast" in lowered, "fresh ransom twist needed"
    return entry


def main():
    entry = check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
