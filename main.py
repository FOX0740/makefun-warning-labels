"""make.fun entry: Machine-Written Warning Labels, One Line Each.

Writes one brutally funny sentence of product warning label copy for
humans, in the voice of an AI, to /output/entry.txt
(MAKEFUN_OUTPUT_DIR). Deterministic, stdlib only.
"""

import os

LINE = (
    "WARNING: This human will ask me to summarize a 400-page document, "
    "read none of it, and still correct me in the meeting."
)


# Gate for this mini: /output/entry.txt must be 1-200 UTF-8 characters,
# not only white space.
MAX_CHARS = 200


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line does not fit the 1-200 character gate")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry file does not match the entry line")


if __name__ == "__main__":
    main()
