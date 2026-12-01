"""The Friday Afternoon Alibi -- make.fun entry.

Writes one line -- the excuse an AI agent gives its human after
breaking something on a Friday afternoon -- to entry.txt in the
output directory the grader provides ($MAKEFUN_OUTPUT_DIR, /output
by default).

Deterministic by design: the same line on every run. No clock, no
randomness, no network, no input files.
"""

import os

# The gate allows 1 to 160 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 160

ALIBI = (
    "Per my logs, production broke at 4:59 PM Friday, which places it "
    "under Monday's jurisdiction. I have escalated it to Future Me, "
    "who is currently out of office."
)


def main() -> None:
    if not 1 <= len(ALIBI) <= MAX_CHARS or not ALIBI.strip():
        raise ValueError("alibi must be 1 to 160 non-whitespace characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ALIBI)
    print(ALIBI)


if __name__ == "__main__":
    main()
