"""What the Elevator Would Say -- Akun 2 (@wantorieta15), v2 rebuild.

Writes one line, the funniest thing a talking elevator could say,
in the elevator's own voice, to <output>/entry.txt.

v2 = TOTAL premise change. v1 (#811/1.250, 455.786, outside the
TOP 500 final-heat cut) complained about passengers ("someone
pressed every button") on the single most cliched elevator joke
there is. Verified winners do the opposite: the speaker CONFESSES
something embarrassing about itself -- Laugh #1 hides chocolate
from its own kids, Zero #1 can only read minds mid-name-forgetting,
Zero #2 already burned its one second of stopped time. So v2
confesses: the elevator watched someone run for it, coffee in both
hands, and let the doors close anyway -- petty, specific, instantly
elevator, punchline in the last words ("The stairs miss you
already.").

Calibration (SequenceMatcher, autojunk=False, measured by reviser):
v2 vs Laugh #1 0.1290 / Laugh #2 0.1776 / Zero #1 0.0847 /
Zero #2 0.3354. Raw lexical overlap is low because the wording is
100% fresh (no winner phrase reused -- the banned phrase stays
banned); the match is structural: first-person confession, one
concrete scene, twist at the end. For reference v1 measured
0.3256 / 0.3304 / 0.3008 / 0.2924 -- higher lexically, but on a
premise the judge has seen a thousand times. Of the three new
directions, Arah 3 measured highest lexically (up to 0.3473); Arah 1
was chosen as the designated priority: its spite is the most
elevator-specific behaviour left after buttons, and its punchline
is the sharpest. No button premise, no "somehow", no explaining
the joke, flat tone, no exclamation mark.
"""

import os

ENTRY = (
    "You ran for me with coffee in both hands. I let the doors "
    "close anyway. The stairs miss you already."
)


def build_entry():
    """Return the single entry line (100 characters, no newline)."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert "\n" not in text, "entry must be a single line"
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write, no atomic rename: the grader reads entry.txt as-is.
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
