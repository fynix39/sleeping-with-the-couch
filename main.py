"""make.fun entry: Your Pillow Texts You at Midnight (v2).

Writes the pillow's one-line midnight text to entry.txt in
$MAKEFUN_OUTPUT_DIR (falling back to /output).

Round 1's entry nagged about laundry and scored far below the
median, so this revision changes angle entirely: the pillow is
not a gross-out witness, it is a jealous partner. The whole joke
is one double meaning -- sleeping *with* the couch -- landed in
a single beat after the classic breakup opener.

Final polish kept the wording at 59 characters: "again" turns a
one-off nap into a forgiven pattern, and a third beat (smelling
the cushions) was cut because it would blunt the clean snap of
that last word.
"""

import os

# Two beats, kept apart so the structure reads at a glance: the
# classic breakup opener sets the register, then the punchline
# lands the double meaning in "sleeping with".
OPENER = "We need to talk."
PUNCHLINE = "You've been sleeping with the couch again."
LINE = f"{OPENER} {PUNCHLINE}"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
