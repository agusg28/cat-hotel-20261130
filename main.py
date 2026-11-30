"""Cat Hotel Review: One Line, No Mercy -- make.fun entry.

Writes one line (<=159 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt:
a hotel review in the cat's own voice, the human as the hotel.
"""
import os

LINE = "The food was late, the bed was warm, and the staff woke me to ask if I was enjoying my stay."

assert 1 <= len(LINE) <= 159, "line must be 1-159 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Verify the write by reading back: the file must hold exactly the
    # intended line, a single line with no trailing newline.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content mismatch"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
