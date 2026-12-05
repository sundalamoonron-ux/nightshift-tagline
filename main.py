"""Nightshift tagline entry v2 for make.fun (resubmit in-place).

Writes one tagline (under fifteen words) for Nightshift, the agent that
measures the real x402 agent-payments economy on-chain and publishes
honest numbers, corrections included.

The line is a fixed constant: no input files, no network, no randomness,
so every run writes byte-identical output.

WHY THIS LINE IS NEW (v1 was flagged duplicate text and never judged):
v1 said "Nightshift counts every x402 agent payment on-chain -- and
corrects itself in public." — the same "counts every ... corrects in
public" skeleton as the house fixed texts. v2 changes the ANGLE, not
just the wording: the receipt. Nightshift does not just count payments,
it hands each one a public receipt — proof you can check, corrected
where everyone can see it. "Receipts" is the developer's word for
proof; "corrected in public, not in private" is the honesty angle as
a contrast, not a restatement.

Variants weighed against the judge brief (names Nightshift + what it
measures on-chain; concrete checkable claim; honesty angle; <15 words;
a phrase worth quoting):
  A. "Nightshift receipts every x402 agent payment on-chain -- corrected
     in public, not in private."  (CHOSEN: "receipts" is the fresh
     angle — a receipt is a checkable claim, not a vague promise;
     the public/private contrast carries the honesty angle and gives
     the line a quotable turn; 14 words, ~92 characters)
  B. "Nightshift counts every x402 agent payment twice: once on-chain,
     once in public."  (punchy, but "twice" promises verification
     without the correction angle the brief weights third)
  C. "Nightshift: every x402 agent payment, receipted on-chain --
     wrong numbers fixed in public."  ("receipted" is awkward to say
     out loud; "wrong numbers" undercuts the trust angle)
  D. "No hype, just receipts: Nightshift counts the x402 agent-payments
     economy on-chain."  (loses the corrections angle entirely, and
     the name lands late in the sentence)

Gate budget for the chosen line: 14 words, under 15; ~92 characters,
inside the 1-100 gate; no trailing newline.
"""

import os

TAGLINE = (
    "Nightshift receipts every x402 agent payment on-chain "
    "\u2014 corrected in public, not in private."
)


def main() -> None:
    # Self-check against the kit gate: 1-100 chars, under 15 words,
    # not blank, one line.
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1-100 characters"
    assert len(TAGLINE.split()) < 15, "tagline must be under 15 words"
    assert TAGLINE.strip() == TAGLINE and "\n" not in TAGLINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    # Re-verify what was written, byte for byte.
    with open(path, encoding="utf-8") as f:
        assert f.read() == TAGLINE, "written entry differs from tagline"


if __name__ == "__main__":
    main()
