"""The Funniest Thing Your Phone Would Say.

A single line, spoken by the phone itself: it has watched its owner
text "on my way" from bed one too many times, and it knows exactly
what job it is really doing in that moment.
"""

import os

# The phone's confession, kept as a tuple of fragments so the setup
# and the punch can be tuned independently.
_FRAGMENTS = (
    "You text 'on my way' while I'm still charging on your nightstand",
    "I'm not your phone anymore, I'm your alibi with a battery percentage",
)


def compose_line():
    """Join the setup and the punch into one spoken line."""
    setup, punch = _FRAGMENTS
    return setup + " — " + punch + "."


def emit(line):
    """Write the line to entry.txt inside the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return target


if __name__ == "__main__":
    emit(compose_line())
