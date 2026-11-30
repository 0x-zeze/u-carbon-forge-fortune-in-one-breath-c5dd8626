from pathlib import Path
import os

FORTUNE = "Not every chime in your pocket calls your name."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MIN_FORTUNE_CHARS = 1
MAX_FORTUNE_CHARS = 80


def main() -> None:
    if not (MIN_FORTUNE_CHARS <= len(FORTUNE) <= MAX_FORTUNE_CHARS):
        raise ValueError(
            f"Fortune must be {MIN_FORTUNE_CHARS}-{MAX_FORTUNE_CHARS} characters, got {len(FORTUNE)}."
        )
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT") or DEFAULT_OUTPUT_PATH)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(FORTUNE.encode("utf-8"))


if __name__ == "__main__":
    main()
