#!/usr/bin/env python3
import os

TEXT = "Tip: After 35, sneezing while holding a 12-kilo toddler triggers a three-day back debuff — save at the couch before attempting stairs."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
