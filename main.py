import os
from pathlib import Path

LINE = "Funny how my idea got promoted in Monday's meeting, just under your name, while the actual promotion went to your nephew."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    path.write_text(LINE + "\n", encoding="utf-8")

    raw = path.read_bytes()
    text = raw.decode("utf-8")
    assert text.endswith("\n") and not text.endswith("\n\n"), "exactly one trailing newline required"
    line = text[:-1]
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, f"line length {len(line)} outside 1-200"
    print(f"OK {len(line)} chars: {line}")


if __name__ == "__main__":
    main()
