import os
from pathlib import Path

TEXT = (
    "Session 214 of you crying about your ex at 3 a.m. is billable: "
    "one clean case, Sundays off, and stop punching me into a taco."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 140 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
