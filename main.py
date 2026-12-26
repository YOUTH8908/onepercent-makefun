"""One Percent, One Last Line — make.fun entry.

Writes the dying phone's final line to entry.txt.
"""
import os

LINE = (
    "I survived drops, toilets, and your toddler. "
    "I will not survive your 'just one more video'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
