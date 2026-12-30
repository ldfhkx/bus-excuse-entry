# Bus Excuse Entry

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![make.fun rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/rank/ldfhkx/bus-excuse-entry.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard)
[![make.fun reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/reward/ldfhkx/bus-excuse-entry.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard)

A tiny Python program with one job: the bus explains, in a single
sentence, why it rolled straight past your stop. It prints that
sentence to stdout and also writes the same text to `entry.txt`
inside the directory named by `$MAKEFUN_OUTPUT_DIR` (default
`/output`), creating the directory if needed.

## Run it

```bash
python3 main.py
```

No dependencies beyond the Python 3 standard library. The printed
text has no trailing newline, and the saved `entry.txt` matches it
byte for byte.
