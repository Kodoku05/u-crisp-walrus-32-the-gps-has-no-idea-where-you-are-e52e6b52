import os
import sys
from pathlib import Path


JOKE = "In 200 metres, your destination will be on the right. It is a lake; arrival is confirmed."


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        entry_path = output_dir / "entry.txt"
        entry_path.write_text(JOKE, encoding="utf-8")
        if entry_path.read_text(encoding="utf-8") != JOKE:
            raise OSError("entry verification failed")
    except OSError as exc:
        print(f"could not write entry: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
