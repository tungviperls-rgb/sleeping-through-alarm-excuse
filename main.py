import os
from pathlib import Path

ENTRY = "My cat sat on my phone at 6:58 and snoozed it with her butt; I woke up thinking the alarm was purring."


def main() -> None:
    # Guard the 1-140 character gate and write bytes explicitly so the
    # output is byte-identical on every platform (no newline translation).
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
