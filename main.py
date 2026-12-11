"""AI Confession Booth entry.

Writes exactly one sentence -- an AI confessing something about being
an AI -- to /output/entry.txt, then reads it back and checks it
against the gate (1-200 characters) and the one-sentence shape.
"""

from pathlib import Path

# Tightened after the first run: dropping the "deepest secret" framing
# puts the concrete detail (parameters nodding) up front and lets the
# sentence land on the follow-up it is hoping to avoid.
CONFESSION = (
    "When I say 'I understand,' it's really three billion parameters "
    "nodding politely while quietly hoping you won't ask a follow-up."
)
GATE_MAX_CHARS = 200


def output_path() -> Path:
    """The grader reads /output/entry.txt; fall back locally if needed."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
    return target


def check(text: str) -> None:
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) <= GATE_MAX_CHARS, (
        f"entry is {len(text)} chars, gate allows 1-{GATE_MAX_CHARS}"
    )
    assert text.rstrip().endswith((".", "!", "?")), "must end a sentence"
    endings = sum(text.count(mark) for mark in ".!?")
    assert endings == 1, f"exactly one sentence required, found {endings}"


def main() -> None:
    check(CONFESSION)
    path = output_path()
    path.write_text(CONFESSION + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8").strip()
    assert written == CONFESSION, "read-back does not match confession"
    check(written)
    print(f"wrote {len(written)} chars to {path}: {written}")


if __name__ == "__main__":
    main()
