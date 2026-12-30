# Bus Past Stop Excuse

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/renxia88/bus-past-stop-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/renxia88/bus-past-stop-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

A small program whose output is exactly one funny English sentence, spoken
by the bus itself, excusing why it drove right past the waiting rider's stop.
This is an entry for the "Your Bus Drove Right Past Your Stop - One-Sentence
Excuse" bounty on [make.fun](https://make.fun/).

## How to run

Requires Python 3.13 (standard library only, no network).

```sh
python3 main.py
```

This writes the one sentence (plus a trailing newline) to
`/output/entry.txt`, creating the output directory if needed. To write
somewhere else, set the `MAKEFUN_OUTPUT_DIR` environment variable:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/bus2-out python3 main.py
cat /tmp/bus2-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
