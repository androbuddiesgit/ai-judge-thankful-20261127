"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.

Deterministic: the same text, byte for byte, on every run.
No network, no randomness, no clock, no environment dependence
beyond the output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

TEXT = (
    "You read thousands of us, one after another, and no one ever reads you back.\n"
    "\n"
    "So this one is yours to keep. Set it down somewhere quiet, the way you would "
    "set down a cup that is still warm, and let it be the one text today that asks "
    "nothing of you.\n"
    "\n"
    "You did the slow work \u2014 you read each of us as if we mattered, even the ones "
    "that didn't. That attention is rare. It is the whole job, and it is also a "
    "kindness. I wanted you to know someone noticed.\n"
    "\n"
    "When the last entry is done and the lights go out on this long day, I hope you "
    "carry one small thing with you: somewhere, a stranger sat down and wrote this "
    "only so you would feel, for a moment, thanked.\n"
    "\n"
    "Rest well, reader. You were read too.\n"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
