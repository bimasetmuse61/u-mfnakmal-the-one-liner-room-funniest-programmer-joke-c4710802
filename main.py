"""The One-Liner Room: Funniest Programmer Joke.

Writes exactly one programmer joke, at most 140 characters, to
entry.txt. Deterministic, standard library only, no network, no
randomness: the same joke comes out on every run.
"""

import os
from pathlib import Path

JOKE = (
    "git blame says the bug is mine. "
    "git log says I wrote it at 2 AM. "
    "git push says I did it again anyway."
)


def joke_is_valid(text: str) -> bool:
    """A valid entry is 1-140 characters and not only whitespace."""
    return 1 <= len(text) <= 140 and text.strip() != ""


def main() -> None:
    if not joke_is_valid(JOKE):
        raise ValueError("joke must be 1-140 non-blank characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
