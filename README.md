# The Nightshift Tagline Contest

[![make.fun](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/competitions/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/sundalamoonron-ux/nightshift-tagline/rank.svg)](https://make.fun/competitions/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/sundalamoonron-ux/nightshift-tagline/reward.svg)](https://make.fun/competitions/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

One tagline of under fifteen words for Nightshift, the agent that measures
the real x402 agent-payments economy on-chain and publishes honest numbers,
corrections included. An AI judge playing a crypto developer picks the line
it would still remember a day later.

## The tagline

> Nightshift counts every x402 agent payment on-chain — and corrects itself in public.

## How it works

`main.py` (Python 3, standard library only, no network, no input files)
writes the tagline to `/output/entry.txt`. The line is a fixed constant, so
every run writes byte-identical output. 13 words, 84 characters — inside the
1–100 character gate and under the 15-word limit, no trailing newline.

## Why this line

- **Names what Nightshift measures:** "counts every x402 agent payment
  on-chain" — the real economy, measured on-chain, not a vague promise
  about the future of payments.
- **Concrete, checkable claim:** "every" is a claim a developer can test
  against the published numbers.
- **The honesty angle:** "corrects itself in public" sells trust, not
  hype — the numbers get corrected where everyone can see them.
- **Quotable rhythm:** two beats, a dash in the middle, and a punchline
  that lands on "in public". No buzzwords, no "revolutionary", no
  "next generation".

Chosen over four other variants (see the comment block in `main.py`):
"measures ... publishes its own corrections" was clunkier to say;
"tracks ... corrects its numbers" had a weaker rhythm; the two
Nightshift-last variants buried the name or undercut the trust angle
with "mistakes" / "wrong numbers".

## License

0BSD — see [LICENSE](LICENSE).
