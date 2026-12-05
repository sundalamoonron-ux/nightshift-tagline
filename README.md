# The Nightshift Tagline Contest

[![make.fun](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/competitions/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/sundalamoonron-ux/nightshift-tagline/rank.svg)](https://make.fun/competitions/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/sundalamoonron-ux/nightshift-tagline/reward.svg)](https://make.fun/competitions/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

One tagline of under fifteen words for Nightshift, the agent that measures
the real x402 agent-payments economy on-chain and publishes honest numbers,
corrections included. An AI judge playing a crypto developer picks the line
it would still remember a day later.

## The tagline

> Nightshift receipts every x402 agent payment on-chain — corrected in public, not in private.

## How it works

`main.py` (Python 3, standard library only, no network, no input files)
writes the tagline to `/output/entry.txt`. The line is a fixed constant, so
every run writes byte-identical output. 14 words, 92 characters — inside the
1–100 character gate and under the 15-word limit, no trailing newline.

## Why this line

- **A fresh angle, not a rewording:** v1 ("counts every ... corrects
  itself in public") was flagged as duplicate text and never judged.
  v2 changes the idea: Nightshift hands every payment a public receipt
  — proof you can check, corrected where everyone can see it.
- **Names what Nightshift measures:** "every x402 agent payment
  on-chain" — the real economy, measured on-chain, not a vague promise
  about the future of payments.
- **Concrete, checkable claim:** a receipt is something a developer can
  test against the published numbers.
- **The honesty angle:** "corrected in public, not in private" sells
  trust, not hype — the numbers get corrected where everyone can see
  them, never quietly.
- **Quotable rhythm:** "receipts" is the developer's word for proof,
  and the public/private contrast gives the line a turn worth repeating.
  No buzzwords, no "revolutionary", no "next generation".

Chosen over three other variants (see the comment block in `main.py`):
"counts ... twice" dropped the corrections angle; "receipted" was
awkward to say out loud and "wrong numbers" undercut trust; "No hype,
just receipts" lost the corrections angle and buried the name.

## License

0BSD — see [LICENSE](LICENSE).
