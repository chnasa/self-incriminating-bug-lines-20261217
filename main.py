"""Self-Incriminating Bug Lines: The Long Comedy Jam — make.fun entry.

One line, written as the subject line of a software bug report whose
reporter is obviously the one at fault. It has to be funny to an
ordinary reader, the blunder unmistakable from the line alone, sharp
enough to read in one breath, with the turn on the last few words.

The setup files a complaint against the app: it keeps suggesting an
ex. Buried inside that complaint is the evidence against the
reporter — he searched her name forty-seven times. The turn then
supplies his motive, and the motive is the verdict: every search was
supposedly proof that he is over her. He never notices that the
defence convicts him, which is exactly why the line works.

Sixteen variants were duelled pairwise and the champion passed the
judge panel before being fixed here. This module's only job is to
write that approved line out byte-for-byte, deterministically, on
every run; the guard below keeps a careless edit from shipping.
"""

import os

# Gate limits from the brief, kept beside the line so an edit that
# breaks them fails loudly in validate() instead of at grading time.
MIN_CHARS = 1
MAX_CHARS = 200
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"

# The approved 88-character line, split at its comic hinge so the
# structure the tournament and panel approved stays explicit.
# SETUP is the complaint that smuggles in the evidence; TURN is the
# confession that lands on the final words. Joining the two beats
# with a single space reproduces the approved text byte-for-byte.
# Do not reword either beat without re-paneling the entry first.
SETUP = "Bug: app keeps suggesting my ex after I searched her name 47 times"
TURN = "to prove I'm over her"
LINE = SETUP + " " + TURN


def validate(line):
    """Guard the brief's gate before anything is written.

    The entry must be a single line of 1-200 characters and must
    not be whitespace-only. This runs on every invocation, ahead
    of the write, so a future edit that breaks the gate fails
    here with a clear message instead of producing a bad entry.
    """
    assert isinstance(line, str), "entry must be text"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        "entry is %d chars, gate allows %d-%d"
        % (len(line), MIN_CHARS, MAX_CHARS)
    )
    assert line.strip(), "entry must not be whitespace-only"
    assert "\n" not in line and "\r" not in line, (
        "entry must be a single line"
    )
    return line


def output_path():
    """Resolve where the grader expects the entry file.

    The default is /output/entry.txt. MAKEFUN_OUTPUT_DIR can
    override the directory so the identical script can also be
    verified locally in a scratch folder without touching /output.
    """
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)


def write_entry(path, line):
    """Write the validated line as UTF-8 plus one trailing newline.

    newline="\\n" pins the line ending on every platform, and the
    explicit chmod keeps the file world-readable (0644) whatever
    umask the grader runs under. Re-running simply overwrites any
    stale entry.txt from a previous run with identical bytes, so
    the output is the same whether the folder started empty or not.
    """
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    """Validate first, then write; never write an unchecked line."""
    checked = validate(LINE)
    write_entry(output_path(), checked)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
