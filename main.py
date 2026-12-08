#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner - entry program.

Writes one line, spoken by a CAPTCHA challenge to the human trying to
prove they are not a robot, to /output/entry.txt (or
$OUTPUT_DIR/entry.txt for local testing).

Candidates considered, judged against the brief (machine's own voice:
suspicion, a tiny bit of power, fake politeness; joke lands on first
read with a real twist; tight, no padding; fresh angle):

1. "Thank you for proving you're human by doing unpaid image-labeling
   work for the machine that just accused you of being one."
   - Strong twist, but the unpaid-labour angle is a well-worn CAPTCHA
     critique, so it risks reading as a familiar robot joke.
2. "Thank you, alleged human. Select every bicycle, miss the blurry
   one, panic, and briefly question your own species."
   - Escalating and specific, but blurry-bicycle tiles are the most
     saturated angle in this field.
3. "Thank you for returning, alleged human. You've passed 400 times,
   but today I've decided to be suspicious."
   - Relatable, but the sting is softer and the setup is longer.
4. "Verification failed: you identified the bicycles far too
   confidently for someone who supposedly has knees."
   - Funny and bodily, but it is a verdict after the fact rather than
     the challenge speaking, and it has no fake politeness.
5. "Please click \\"I'm not a robot\\" again. I believe you; I just
   enjoy watching you ask a checkbox for permission."
   - Chosen. It is unmistakably the CAPTCHA speaking ("please click
     again"), the politeness is fake, and the twist reverses the
     suspicion: the machine already believes the human and is only
     exercising its tiny power for pleasure. The checkbox-as-gatekeeper
     image is fresh next to the usual traffic-light and bicycle tiles,
     and the line is tight with no warm-up or second line.

The program validates the line against the competition gate first:
UTF-8 text, 1-200 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    'Please click "I\'m not a robot" again. I believe you; '
    "I just enjoy watching you ask a checkbox for permission."
)


def main():
    text = LINE
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print(
            "gate failure: entry has leading or trailing whitespace",
            file=sys.stderr,
        )
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(
            "gate failure: entry is %d characters, gate needs 1-200"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
