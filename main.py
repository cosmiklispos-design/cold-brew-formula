import os
from pathlib import Path

ENTRY = (
    "80g coffee (coarse, sea-salt grind) + 640g cold water (1:8) in jar; "
    "stir, steep 18h in fridge, paper-filter. Dilute 1:1. "
    "Secret: never squeeze grounds—bitterness stays behind."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
