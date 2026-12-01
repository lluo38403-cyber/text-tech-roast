"""One-Line Tech Roast — make.fun entry.

Writes one line to /output/entry.txt: a roast of the cloud. The cloud is
just someone else's computer, and today that someone else's computer is
down, which somehow makes it the speaker's problem again. The joke takes
the familiar definition of the cloud and lands the punchline on who ends
up paying for the outage.
"""

import os

ENTRY = (
    "The cloud is just someone else's computer, and today someone else's "
    "computer is down, which makes it my problem again."
)

MAX_CHARS = 160


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    )
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line"
    )
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Written byte-for-byte with no trailing newline, so the file holds
    # exactly len(ENTRY) characters and nothing else.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        assert handle.read() == text, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
