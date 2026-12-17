"""Write one reusable cold-email subject-line formula plus a filled example.

Design notes:
- The recipient's name earns the first glance without a spammy hook.
- A named peer plus a measurable result gives concrete proof, not praise.
- "without [costly pain]" names the trade-off a busy reader fears most.
- Four obvious slots let any outreach team refill it for a new recipient,
  offer, or sender without rewriting the structure.
"""

import os

ENTRY = (
    "[Name] — how [peer company] [measurable result] "
    "without [costly pain]?\n"
    "Example: Maya — how Loop cut ticket backlog 32% without hiring?"
)


def validate(text: str) -> None:
    """Mirror the gate (1-280 chars) and the brief (formula + example,
    under 40 words) so an edit cannot silently break either."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text.split()) >= 40:
        raise ValueError(f"entry must be under 40 words, got {len(text.split())}")
    formula, _, example = text.partition("\nExample: ")
    for slot in ("[Name]", "[peer company]", "[measurable result]", "[costly pain]"):
        if slot not in formula:
            raise ValueError(f"formula is missing slot {slot}")
    if not example.endswith("?") or " without " not in example:
        raise ValueError("example must mirror the formula and end with '?'")


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
