"""Write the entry for make.fun "The Worst Pizza Topping".

One funny line pitching a terrible pizza topping, under 200 characters
(the gate is 1-200 characters of UTF-8 text, not only white space).
Writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Pure standard library; output is byte-identical on every run.
"""
import os
from pathlib import Path

LINE = (
    "Try our new wet-sock pizza: one sock, lightly toasted, "
    "zero flavour \u2014 but the crunch pairs beautifully with regret."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
