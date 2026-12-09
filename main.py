# wifi-password-punchline — main.py
# Entry for make.fun's "Wi-Fi Password Punchline Sprint" bounty.
# The program prints one original one-liner about a Wi-Fi password and
# writes it, byte for byte, to /output/entry.txt. The joke is a divorce
# settlement over the router's two bands: Mum takes the 5GHz, Dad takes
# the 2.4GHz, and the password still promises "Forever" — dated 2020.
# Same text on every run: no randomness, no clock, no network, no input.

import os
import sys

ENTRY = (
    "After the divorce, Mum kept the 5GHz and Dad kept the 2.4GHz. "
    "The password is still 'Forever2020!'"
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def entry_text() -> str:
    """Return the single-line entry text, unchanged every run."""
    return ENTRY


def gate_ok(text: str) -> str | None:
    """Return an error string if the text breaks the bounty gate, else None."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return f"entry is {len(text)} characters, gate needs {MIN_CHARS}-{MAX_CHARS}"
    if not text.strip():
        return "entry is only white space"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def save_entry(path: str = OUTPUT_PATH) -> str:
    """Check the gate, write the entry, and return the text written."""
    text = entry_text()
    problem = gate_ok(text)
    if problem is not None:
        raise ValueError(problem)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return text


def main() -> int:
    text = save_entry()
    print(f"{text} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
