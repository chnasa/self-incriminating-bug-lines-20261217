"""Self-Incriminating Bug Lines: The Long Comedy Jam — make.fun entry.

The brief asks for one line written as the subject line of a software
bug report whose reporter is obviously the one at fault: funny to an
ordinary reader, blunder unmistakable from the line alone, sharp
enough to read in one breath, with the turn on the last few words.

The line below files its complaint against the app while confessing
the whole case against the reporter: forty-seven searches for an ex,
each one supposedly proof of being over her. The count is the
evidence, and the motive in the final clause is the verdict the
reporter never notices delivering. Sixteen variants were duelled
pairwise before this champion was fixed here; this module's only job
is to write it out byte-for-byte, deterministically, on every run.
"""

import os

# Gate limits, kept beside the line so an edit that breaks them
# fails loudly in validate() instead of at grading time.
MIN_CHARS = 1
MAX_CHARS = 200
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"

# The line is assembled from its two beats so the structure the
# tournament and panel approved stays explicit: the complaint first,
# then the confession that convicts the reporter. Joining them with
# a single space reproduces the approved 88-character text
# byte-for-byte; do not reword either beat without re-paneling.
COMPLAINT = "Bug: app keeps suggesting my ex after I searched her name 47 times"
CONFESSION = "to prove I'm over her"
LINE = COMPLAINT + " " + CONFESSION


def validate(line):
    """Fail fast if the line ever stops meeting the brief.

    One line only, 1-200 characters, not whitespace-only.
    Checked on every run so a careless future edit cannot
    silently ship an over-length or multi-line entry.
    """
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        "entry is %d chars, gate allows %d-%d"
        % (len(line), MIN_CHARS, MAX_CHARS)
    )
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    return line


def output_path():
    """Where the grader expects the entry.

    MAKEFUN_OUTPUT_DIR overrides the default /output so the same
    script can be verified locally in a scratch directory.
    """
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)


def write_entry(path, line):
    """Write the line as UTF-8 with a single trailing newline.

    newline="\\n" pins the line ending on every platform, and the
    explicit chmod keeps the file world-readable (0644) whatever
    umask the grader runs under. Re-running overwrites any stale
    entry.txt from a previous run with identical bytes.
    """
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    write_entry(output_path(), validate(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
