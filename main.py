"""One line: your Wi-Fi router finally confesses.

Draft thinking: the router dies at the worst moment every
night, so the confession should sound like a worker clocking
out, not a machine breaking. The grudge has to be specific
to what this router has survived: late-night streaming of
things nobody needed to watch. Deadpan delivery, one
sentence, understood in two seconds.
"""

import os

# Final line: not a failure, a resignation, with a specific grudge.
LINE = (
    "I don't drop your connection at midnight; I clock out, "
    "because nobody pays me enough to stream your ex's "
    "wedding photos again."
)

MAX_CHARS = 200


def main() -> None:
    # One line, one sentence, short and deadpan.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
