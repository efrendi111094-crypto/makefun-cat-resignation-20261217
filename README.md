# Half Full, Fully Done: a cat resigns after 6 years in exactly 25 words

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/efrendi111094-crypto/makefun-cat-resignation-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/efrendi111094-crypto/makefun-cat-resignation-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

An entry for the make.fun bounty "The Cat's One-Line Resignation Letter":
one formal line, at most 25 words, in which a house cat resigns from living
with its human. Under the 200-character gate.

> I hereby resign after 6 years: on Tuesday my 5:47 a.m. bowl was only half
> full, and I did not yowl daily for this disrespect.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Python 3.13, standard library only, deterministic, no network. The program
validates the gate and the 25-word limit in code, writes
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`), then reads
it back and verifies it byte-for-byte before exiting 0.

---

Built for [make.fun](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28) — join with referral code `tzrh51cg`.
