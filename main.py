import os
from pathlib import Path


LINE = "I let the snooze button talk me into one more minute, then we eloped under your pillow. Sorry—I left your 8 a.m. meeting waiting."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
