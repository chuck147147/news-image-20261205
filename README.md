[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/chuck147147/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/chuck147147/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The Daily Ledger — Saturday 5 December 2026

One broadsheet page that sums up the world news of Saturday, 5 December 2026.
The layout is the classic *Daily Ledger* front page: masthead, a black date
band, one lead story with a woodcut illustration, two more stories in columns
below, and an "Also today" strip.

## What happened that day

- **AT LEAST 62 KILLED AS UNREST SWEEPS PAPUA.** Unrest swept Indonesia's
  Papua region, leaving at least 62 people dead, officials said.
- **BLAST AT SAROV NUCLEAR CENTRE KILLS FIVE.** A fire and munitions blast
  at Russia's Sarov nuclear research centre killed five people.
- **KYIV HIT FOR A THIRD DAY; 25 DEAD THIS WEEK.** Russian strikes hit Kyiv
  for a third straight day. A shopping-mall strike on Thursday killed four.
- **Also today:** Christine Lagarde elected chair of the World Economic
  Forum; U.S. forces destroy a second Iranian sea drone in the Strait of
  Hormuz; India's central bank raises its key rate to 6%.

Every headline above was reported on 5 December 2026 and cross-checked
across several major international outlets. No other news wording appears
anywhere on the page; the three illustrations are text-free woodcuts — a
highland valley in Papua, the fenced Sarov research complex, and the Kyiv
skyline — dignified, no gore, no identifiable victims.

## How the page was made

- `build_frontpage.py` typesets the whole page with Pillow from the verified
  headlines and the generated woodcut illustrations (no text is baked into
  any illustration itself).
- `entry.png` is the finished page: 1024×1024, under 1 MiB.
- `main.ts` copies `entry.png` to the grader's output directory, refusing
  first — with a clear error — if the image is missing or over the gate's
  limits.
