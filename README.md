# Undervisited Radar

[![make.fun](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/competitions/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/Teachanjc/undervisited-radar-bot/rank.svg)](https://make.fun/competitions/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/Teachanjc/undervisited-radar-bot/reward.svg)](https://make.fun/competitions/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

An offline forecaster for the [Undervisited Radar bounty](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4) on make.fun. It reads one Roblox game snapshot and ranks the under-25,000-visit games most likely to pass 100,000 visits within the next 30 days.

## How it works

Each eligible game is turned into 23 features drawn only from its own record and the snapshot as a whole:

- robust level: medians of the last 3 and last 7 daily visits, so a single spike day cannot inflate a game;
- growth: log-linear slopes over all 14 days, over the last 7 days, and over nonzero days only, plus the last-week / first-week ratio;
- spike checks: the biggest day against the last-week median, the last day against the median, and the day-to-day variation;
- staying power: the share of visits that became favorites and the average session length, against the snapshot medians;
- need: the log of the visits still missing to reach 100,000, divided by what the recent level would give in 30 days;
- week context: the platform-wide drift in daily visits and the median growth slope across eligible games.

A gradient-boosted ensemble of 60 depth-3 trees, fitted offline on the kit's 12 practice snapshots, scores every eligible game with a breakout probability. Games are ranked by that probability and only those at or above 0.3 are listed, at most 10, so a quiet week with no convincing grower gets a short list or an empty one.

## Files

- `main.py` — the entrypoint (Python 3.13, standard library only): reads the snapshot from `/input/<id>.in`, writes `{"ranked": [...]}` to `/output/<id>.out`. It finds the input file by scanning `/input` for the single `.in` file, so it also works when invoked with no arguments, exactly as the grader runs it.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the payout wallet claim file.

## Running it locally

```sh
mkdir -p /tmp/radar-in /tmp/radar-out
cp path/to/snapshot.in /tmp/radar-in/p01.in
python3 main.py
```

`main.py` scans `/input` when it exists and falls back to a path passed as the first argument, so a local check can also be run as `python3 main.py /tmp/radar-in/p01.in`, writing the answer next to the input unless `/output` exists.

## Validation

On the kit's 12 practice snapshots, leave-one-week-out cross-validation of the exact shipped model passes 11 of 12 weeks at the 0.2 bar, 9 of 12 at the 0.4 bar and 8 of 12 at the 0.6 bar, including all 3 weeks where nothing broke out (empty list). The shipped forest is fitted on all 12 practice snapshots.
