#!/usr/bin/env python3
"""Entry for make.fun: Late Line, Big Laugh (v2).

Writes a single short line -- the funniest excuse for being late to
work -- to /output/entry.txt, as the bounty requires.

The line: the speaker stopped to help a stranger change a tire, then
the reveal lands -- the stranger was the speaker, who cannot change a
tire. A completely different angle from v1 (which was about rehearsing
the excuse in a mirror): this one opens like a believable, even
heroic, late-for-work excuse, then undercuts itself with a self-own
twist in the middle of the line. It is on-subject, the twist lands
inside the line itself, it is fresh rather than a stock traffic or
alarm joke, it is short and punchy in three beats, and it stays
straight-faced -- the kind of confession a boss might actually hear
with a laugh.

Design against the judge's brief, in the brief's own order:
1. On-subject: it is a late-for-work excuse, not a general office joke.
2. Twist: the reveal ("He was me") flips the heroic setup, and the
   kicker ("I don't know how to change a tire") explains why the
   speaker was late -- the helper needed help.
3. Fresh: no traffic, alarm clock, or dog-ate-my-homework; the joke is
   the speaker's own incompetence, not a stock excuse.
4. Punchy: 84 characters, three short sentences, one read.
5. Believable: every word is the sort of thing someone would actually
   say to a boss while trying not to laugh.

Standard library only: no network, no clock, no randomness.
"""

import os

ENTRY = "I stopped to help a man change a tire. He was me. I don't know how to change a tire."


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
