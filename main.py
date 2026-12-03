"""The Worst Excuse for Replying "K" to a Three-Paragraph Message.

Writes one funny one-line excuse to entry.txt.
The grader sets MAKEFUN_OUTPUT_DIR; locally it defaults to ./output.
"""

import os

EXCUSE = (
    "I was halfway through a heartfelt reply when my phone died, so it sent "
    "the draft as it stood: 'k'. The other 400 words are still in my head, "
    "thriving."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(f"Wrote {len(EXCUSE)} chars to {path}")


if __name__ == "__main__":
    main()
