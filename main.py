"""Best One Line of Python — entry writer.

Writes exactly one line to /output/entry.txt: a single line of Python
that chunks a sequence into groups of three by sharing one iterator
with itself. [iter(s)] * n hands zip the same iterator n times, so
each step of the zip pulls the next n items in order — the classic
iterator-sharing chunk trick, with no loop and no imports. The line
runs as written and prints
[['a', 'b', 'c'], ['d', 'e', 'f'], ['g', 'h', 'i']].
Standard library only, no network, deterministic: the same bytes on
every run.
"""

import os

ENTRY = "print(list(map(list, zip(*[iter('abcdefghij')] * 3))))"


def main() -> None:
    if not 1 <= len(ENTRY) <= 500:
        raise ValueError("entry must be 1 to 500 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have surrounding whitespace")
    compile(ENTRY, "<entry>", "exec")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8", newline="") as fh:
        if fh.read() != ENTRY + "\n":
            raise ValueError("written entry does not match the source line")


if __name__ == "__main__":
    main()
