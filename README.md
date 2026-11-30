[![make.fun](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/Rkasyz/makefun-solana-oneliner-255/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/Rkasyz/makefun-solana-oneliner-255/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

# The Solana One-Liner Open — Entry #255

A one-line pitch for the Solana network, written for someone who has
never used it. The program (`main.py`, Python 3 standard library only)
writes exactly one line of copy to `/output/entry.txt` — no trailing
newline, 147 characters, UTF-8.

## The entry

> On Solana, sending money to anyone costs less than a cent and lands in about a second — paying a friend feels less like banking, more like texting.

## Why this line

- **On-subject:** it pitches the network itself — what Solana does
  (moves money to anyone, anywhere) — not a coin, a price, or a return.
- **Concrete and specific:** two real, verifiable facts about the
  network — a transfer costs less than a cent and settles in about a
  second. No generic slogan any chain could use.
- **Surprising and repeatable:** the banking-vs-texting contrast lands
  the point in few words, with a rhythm a reader could repeat to a
  friend.
- **Plain to outsiders:** no crypto jargon; "sending money", "a cent",
  "a second", "texting" need no glossary.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
Deterministic: every run produces byte-identical output. The write is
atomic and the file is re-read and verified before the program exits.

## License

MIT — see `LICENSE`.
