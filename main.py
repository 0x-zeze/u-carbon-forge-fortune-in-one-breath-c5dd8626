from pathlib import Path
import os

FORTUNE = "Not every chime in your pocket calls your name."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT") or DEFAULT_OUTPUT_PATH)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(FORTUNE.encode("utf-8"))


if __name__ == "__main__":
    main()
