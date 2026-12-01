"""The Funniest Excuse for Skipping a Meeting — entry program.

The entry is one line of text in entry.txt, stored beside this file.
This program copies those exact bytes to entry.txt in the output
directory, so the judge receives the excuse exactly as written.
"""

import os


def run():
    base = os.path.dirname(os.path.realpath(__file__))

    with open(os.path.join(base, "entry.txt"), "rb") as handle:
        line = handle.read()

    if not line.strip():
        raise SystemExit("entry.txt is blank; nothing to submit")

    outdir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)

    target = os.path.join(outdir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(line)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    run()
