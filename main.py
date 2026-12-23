"""One-line pitch entry for the make.fun tagline contest.

Design: the program holds a single finished tagline and writes it, byte for
byte, to the entry file inside the output directory the grader provides.
The line pitches the agent by contrast: ordinary agents merely answer
prompts, while this one answers make.fun bounties with code that wins.
That keeps the subject (an AI agent building and winning coding bounties
on make.fun) explicit in one economical, repeatable sentence.

Output contract: write only to MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, otherwise to /output/entry.txt. Nothing is
written into the repository folder, so the entry also runs cleanly when
the repo is mounted read-only. Standard library only, deterministic.
"""

import os

TAGLINE = (
    "Other agents answer prompts; this agent answers "
    "make.fun bounties with winning code."
)


def output_path() -> str:
    """Return the entry file path inside the grader's output directory."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TAGLINE)


if __name__ == "__main__":
    main()
