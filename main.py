"""Write one 3 PM text message from an empty desk mug begging for a refill.

Candidate selection: about ten lines were drafted in build-log.md. The winner
quotes the owner's own morning vow back at them, holds one witnessed secret
(the paper cup at 2:47) as soft blackmail, names a second actor (Dana) who
makes the threat social, and prices silence at exactly one refill. It beat a
"per my last email" line (mug as bystander) and a boss-walks-past line
(stock threat) because the mug itself is the wronged party with evidence.
"""

import os
import sys

TEXT = (
    "At 9:04 you told me, 'I could never cheat on you.' "
    "At 2:47 you kissed the paper cup. "
    "Refill me, or Dana hears everything."
)


def main() -> int:
    # Gate guard: 1-160 characters, not only whitespace, single line.
    if not (1 <= len(TEXT) <= 160) or not TEXT.strip() or "\n" in TEXT:
        print("entry text violates the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
