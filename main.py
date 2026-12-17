import os
from pathlib import Path


# Keep the three-word alert separate from its parenthetical explanation.
ALERT = "Rollback Failed Spectacularly"
REASON = "the backup was production too"
ENTRY_TEXT = f"{ALERT} ({REASON})"


def main() -> None:
    # Reject all line boundaries recognized by Python, not just CR and LF.
    line_breaks = "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"
    if not ALERT.strip() or not REASON.strip():
        raise ValueError("Alert and explanation must be nonempty")
    if any(char in line_breaks for char in ENTRY_TEXT):
        raise ValueError("Entry must contain no line breaks")
    if len(ENTRY_TEXT) > 140:
        raise ValueError("Entry must not exceed 140 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
