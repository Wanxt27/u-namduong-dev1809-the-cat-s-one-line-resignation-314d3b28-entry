"""Unpaid Yowling, No Promotion.

A house cat's formal one-line resignation letter, left on the counter.
"""

from pathlib import Path

LINE = (
    "Dear Management, I resign effective immediately: six years of "
    "unpaid 6 a.m. yowling, and the red dot was never a promotion."
)


def check_gate(line: str) -> None:
    """Hold the letter to the bounty gate before it leaves the counter."""
    if not 1 <= len(line) <= 200:
        raise ValueError("resignation letter must be 1-200 characters")
    if len(line.split()) > 25:
        raise ValueError("resignation letter must be at most 25 words")
    if "\n" in line or not line.strip():
        raise ValueError("resignation letter must be one non-empty line")


def main() -> None:
    check_gate(LINE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    staging = output_dir / ".entry.txt.tmp"
    staging.write_bytes(payload)
    staging.replace(output_dir / "entry.txt")
    if (output_dir / "entry.txt").read_bytes() != payload:
        raise RuntimeError("entry.txt readback did not match the letter")


if __name__ == "__main__":
    main()
