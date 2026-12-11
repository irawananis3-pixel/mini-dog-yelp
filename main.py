import os
from pathlib import Path

ENTRY = (
    "★★★★☆: He hides treats in the blue mug, pretends the vacuum "
    "isn't a monster, and calls my 3 a.m. hallway patrol 'a problem.' "
    "One star off. I rebook nightly for his warm feet."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
