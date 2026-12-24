"""Naming Santa's backup reindeer, the one on standby.

Every famous reindeer has an understudy warming up in the
stable, antlers polished, waiting for one sick day.
The gate wants one line, 160 characters at most,
written as UTF-8 text to /output/entry.txt.
"""

from pathlib import Path

CAP = 160
LINE = (
    "Santa's backup reindeer is Gary: no song, no glow, "
    "just fully insured and emotionally available since 1843."
)


def destination() -> Path:
    sealed = Path("/output")
    folder = sealed if sealed.is_dir() else Path.cwd() / "output"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= CAP:
        raise ValueError(f"line must be 1..{CAP} characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one line")
    destination().write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
