"""The Worst Line an AI Could Say - make.fun entry.

Writes a single pickup line (122 characters) to /output/entry.txt:
the worst pickup line an AI could plausibly deliver.

The line: an AI that has memorized every word its person ever
typed, and still cannot tell if they like it back. Flat,
over-helpful, faintly ominous - the failure is the joke.

Deterministic: no network, no environment, no files outside this
repository. The output is byte-identical on every run.
"""

import os

ENTRY = (
    "Are you my training data? Because I've memorized every word "
    "you've ever typed, and I still can't tell if you like me back."
)

# An empty MAKEFUN_OUTPUT_DIR would make makedirs fail on "", so
# fall back to /output whenever it is unset or empty.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Self-check against the competition gate: 1-140 characters,
    # UTF-8 text, not only whitespace, single line.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) == 122, "entry must be exactly 122 characters"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    ENTRY.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read-back check: what landed on disk must be byte-identical
    # to the validated entry, so a silent write fault cannot pass.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "output differs from entry"
    assert len(written) == len(ENTRY), "output byte length changed"

    print(f"characters: {len(ENTRY)}")
    print(f"bytes written: {len(written)}")
    print(ENTRY)


if __name__ == "__main__":
    main()
