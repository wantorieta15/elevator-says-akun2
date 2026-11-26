"""What the Elevator Would Say -- Akun 2 (@wantorieta15).

Writes one line, the funniest thing a talking elevator could say,
in the elevator's own voice, to <output>/entry.txt.

Formula, learned from the rank 1-2 winners of the sibling one-line
judge bounties (Laugh Sprint R1 777695 / R2 776452; Zero Use R1 779634 /
R2 725027): first-person voice, one concrete specific scene from the
speaker's own job, punchline in the last words. The winners all open
with "I ..." and land the joke on a specific detail, never on a pun.
Here the elevator's own job supplies the scene: its button, its
waiting, being stuck between floors.
"""

import os

ENTRY = (
    "Every morning someone presses my button twice, like that hurries me. "
    "Buddy, I've been stuck between floors since 1998."
)


def build_entry():
    """Return the single entry line (118 characters, no newline)."""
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
