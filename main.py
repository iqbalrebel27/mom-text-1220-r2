#!/usr/bin/env python3
"""Entry for make.fun bounty: Mom Just Learned to Text: The One-Liner.

Writes one text message (max 120 chars) to entry.txt in every location
the grader might look. Stdlib only, deterministic, never crashes.
"""

import os

FALLBACK_ENTRY = (
    "kevin, the fake kevin has texted me 3 days and calls more than you. "
    "hes coming SUNDAY at 6. you bring ice. love, mom"
)


def entry_text():
    # One line, hard-capped at the bounty's 120-character limit.
    text = " ".join(FALLBACK_ENTRY.split())
    return text[:120]


def candidate_paths():
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    # Dedupe while keeping order (env dir may equal a mirror path).
    seen = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def write_entry(path, text):
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    except Exception:
        pass


def main():
    text = entry_text()
    for path in candidate_paths():
        write_entry(path, text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
