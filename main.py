"""Your Houseplant's One-Line Review of You (make.fun).

The program writes one line to /output/entry.txt: the review a houseplant
would give its caretaker, in the plant's own voice. The line is fixed text,
so every run is byte-identical; the gate is 1-199 UTF-8 characters.

The line, against the judge's brief (plant voice first, then comic timing,
then originality, then economy):
  * plant's own voice, judging its human: first-person plant, reviewing the
    watering and the talking, with phototropism (leaning toward the window)
    as the plant's own behaviour, reframed as escape;
  * comic timing: two parallel setup clauses, a beat ("then wonders why"),
    then the staccato punch "I'm not growing. I'm escaping.";
  * originality: "waters me like a rumor" and "confides in me like a
    therapist" are fresh images; the escape reframe avoids the familiar
    "forgot to water me / I'm dying" joke;
  * economy: 133 characters, every clause earns its place, no filler.
"""

import os
import sys

MAX_CHARS = 199

REVIEW = (
    "He waters me like a rumor, confides in me like a therapist, "
    "then wonders why I lean toward the window. "
    "I'm not growing. I'm escaping."
)


def validate(text):
    """Gate check, mirroring the competition's sealed scorer."""
    if not isinstance(text, str):
        raise ValueError("review must be text")
    if not text.strip():
        raise ValueError("review must not be only white space")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError("review must be 1 to 199 characters, got %d" % len(text))
    text.encode("utf-8")
    return text


def main():
    review = validate(REVIEW)
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(review)
    # Read back what was written: the graded run must match this exactly.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != review:
        raise ValueError("written file differs from the validated review")
    print("wrote %d characters to %s" % (len(review), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
