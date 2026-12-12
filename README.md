# Your Wallet the Day After Payday: One Honest Line

[![make.fun · u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/fagamers1234-alt/payday-wallet-akun3/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/fagamers1234-alt/payday-wallet-akun3/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

Entry for the [make.fun competition `u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22`](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22) (Akun 3, Joy Boy Office).

`main.py` writes a single honest wallet line (152 characters) to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). The wallet speaks in its own voice: filled with Rp4,2 juta on Friday payday, down to Rp87 ribu by Saturday morning — rent Rp1,5 juta, electricity Rp320 ribu, and the "only Rp25 ribu" ayam geprek ordered three times.

The program validates the entry against the sealed gate (UTF-8, 1–200 characters, not only whitespace, one line) and refuses to write an entry that would fail it.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/payday-out python3 main.py
cat /tmp/payday-out/entry.txt
```
