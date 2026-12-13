"""Write one bathroom-mirror note to entry.txt."""

import os

NOTE = (
    "Morning, gorgeous — your hair's doing parkour, there's toothpaste "
    "on your chin, and you're still my favorite view."
)


def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented fallback.
    # MAKEFUN_INPUT_DIR is unused: this entry needs no input data.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    assert 1 <= len(NOTE) <= 140
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()
