"""The Funniest Lazy One-Liner.

Builds one original joke about laziness from its parts, checks the
finished line against the entry rules, prints it, and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt when that directory is set.

Stdlib only. No clock, no network, no randomness. Deterministic.
"""

import os

# The lazy shortcut, as a list of the strings tied, in order.
STRINGS = [
    "the light switch",
    "that string",
]

SETUP = "I tied a string to %s so I could turn it off from bed"
TWIST = "then I tied a second string to %s"
PAYOFF = "and now I just lie here admiring the engineering and calling it home automation"


def build_line():
    """Assemble the one-liner from its parts."""
    count = len(STRINGS)
    if count != 2:
        raise ValueError("expected exactly two strings, got %d" % count)
    first = SETUP % STRINGS[0]
    second = TWIST % STRINGS[1]
    return "%s, %s, %s." % (first, second, PAYOFF)


def check_line(line):
    """Verify the finished line against the entry rules."""
    words = line.split()
    word_count = len(words)
    if not 20 <= word_count <= 45:
        raise ValueError("word count %d outside 20-45" % word_count)
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    # The word "string" is said three times: "a string", "a second
    # string", "that string" -- while only two strings are tied.
    if line.count("string") != 3:
        raise ValueError("line must mention 'string' three times, got %d" % line.count("string"))
    if len(line) > 220:
        raise ValueError("line is %d chars, over the 220 cap" % len(line))
    if "\n" in line:
        raise ValueError("line must be a single line")
    return word_count


def main():
    line = build_line()
    word_count = check_line(line)
    print(line)
    print("words: %d, strings tied: %d, 'string' said: %d times"
          % (word_count, len(STRINGS), line.count("string")))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        with open(path, encoding="utf-8") as handle:
            written = handle.read()
        if written != line + "\n":
            raise ValueError("entry.txt read-back mismatch")
        print("wrote %s" % path)


if __name__ == "__main__":
    main()
