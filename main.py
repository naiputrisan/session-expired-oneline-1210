"""One-line expired-session notice, written to /output/entry.txt."""

import os

LINE = (
    "Your session expired mid-sentence \u2014 please log in again to rewrite, "
    "from memory, the perfect paragraph we deleted while you were still writing it."
)


def main() -> None:
    # Kit gate: exactly one line, 1-199 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} characters"
    assert LINE.strip(), "entry must not be blank"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
