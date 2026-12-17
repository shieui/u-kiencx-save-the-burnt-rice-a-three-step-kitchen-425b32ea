"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short English steps to /output/entry.txt.
Standard library only; no external binaries.

The rescue in one line: stop the heat without stirring the smoke through
the good rice, lift only the pale top layer well clear of the crust so no
charred bits come along, then fluff gently and let a damp towel lift the
burnt smell before serving.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 280

STEPS = [
    "1. Off the heat, lid on, don't stir \u2014 stirring spreads the smoke. "
    "Rest 2 minutes.",
    "2. Spoon only pale top rice into a warm bowl, stopping well above "
    "the crust; never scrape the bottom.",
    "3. Fluff gently, cover with a damp clean towel 1 minute to lift "
    "burnt smell, then serve.",
]


def entry_text():
    text = "\n".join(STEPS)
    validate(text)
    return text


def validate(text):
    """Fail loudly rather than write an entry the gate would refuse."""
    if len(STEPS) != 3:
        raise ValueError("entry must have exactly three steps")
    for number, step in enumerate(STEPS, start=1):
        if not step.startswith("%d. " % number):
            raise ValueError("step %d is not numbered in order" % number)
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows 1-%d" % (len(text), MAX_CHARS)
        )
    # The gate reads UTF-8; make sure the text round-trips as UTF-8.
    text.encode("utf-8").decode("utf-8")


def write_entry(path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = entry_text().encode("utf-8")
    # Write the file itself with a readable mode. Never chmod the output
    # directory: in the grader it is a root-owned mount point.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)
    # os.open's mode only applies to a newly created file, so fix the mode
    # of the file we wrote in case it already existed with tighter rights.
    os.chmod(path, 0o644)


def main():
    write_entry()


if __name__ == "__main__":
    main()
