import os
from pathlib import Path


ENTRY = (
    "Sear scallops until golden on one side, then flip and baste with butter "
    "until it smells nutty, finishing with a squeeze of lemon."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
