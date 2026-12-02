#!/usr/bin/env python3
"""Entry for make.fun: Late Line, Big Laugh.

Writes a single short line -- the funniest excuse for being late to
work -- to /output/entry.txt, as the bounty requires.

The line: the excuse is that the speaker spent the morning rehearsing
the excuse. It is on-subject (a late-for-work excuse), the twist lands
inside the line itself, it is fresh rather than a stock traffic or
alarm joke, it is short and punchy, and it is the kind of
self-deprecating confession a boss might actually hear with a smile.

Standard library only: no network, no clock, no randomness.
"""

import os

ENTRY = "Traffic was fine. I just spent 40 minutes rehearsing this excuse in the mirror."


def main():
    # Gate self-check, mirroring the sealed scorer: /output/entry.txt
    # must be UTF-8 text of 1 to 140 characters, not only whitespace,
    # and a single line (the task asks for one short line).
    text = ENTRY
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # Fail loudly on non-UTF-8 rather than writing bad bytes.

    here = os.path.dirname(os.path.abspath(__file__))
    paths = ["/output/entry.txt", os.path.join(here, "output", "entry.txt")]
    written = []
    for path in paths:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            os.chmod(path, 0o644)
            # Read it back: the file on disk must be byte-for-byte the
            # entry we checked above, or the run has failed.
            with open(path, "r", encoding="utf-8", newline="") as f:
                if f.read() != text:
                    raise ValueError("written entry does not match checked entry: %s" % path)
            written.append(path)
        except OSError:
            # A missing /output must not crash the run.
            continue
    if not written:
        raise OSError("could not write entry to any output path")


if __name__ == "__main__":
    main()
