"""One-line call for Solana's lowest price over the next 24 hours."""

from pathlib import Path

# The call commits to a single exact low, then gives the level-based
# reason: repeated failure at $60 after printing $58.68.
CALL = (
    "$57.42 \u2014 SOL keeps failing to reclaim $60 after a $58.68 low; "
    "expect one stop-run under support before buyers step in."
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Fail loudly rather than emit a line the gate would refuse."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"call is {len(text)} characters, gate allows 1-180")
    if not text.strip():
        raise ValueError("call is only white space")
    text.encode("utf-8")  # raises if the line is not encodable as UTF-8


def main() -> None:
    check_gate(CALL)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
