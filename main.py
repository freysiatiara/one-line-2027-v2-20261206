"""One Line, 2027 (v2) — writes a single bold prediction sentence to entry.txt.

Stdlib only. Resolves the output path as ENTRY_OUTPUT, else OUTPUT_DIR /
MAKEFUN_OUTPUT_DIR, else /output/entry.txt. Writes with plain open/write
and chmods the file 0644 (never tempfile.mkstemp: mode 0600 is rejected).
"""

import os

ENTRY = (
    "In 2027, Bitcoin's largest holder will be a government that once "
    "banned it, and the ban will still be on the books."
)


def resolve_output_path():
    path = os.environ.get("ENTRY_OUTPUT")
    if path:
        return path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    sentence = ENTRY.strip()
    if not 1 <= len(sentence) <= 200:
        raise ValueError("entry must be 1-200 chars, got %d" % len(sentence))
    if not sentence.endswith(".") or sentence.count(".") != 1:
        raise ValueError("entry must end with exactly one terminal period")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
