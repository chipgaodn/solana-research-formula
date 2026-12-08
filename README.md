[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/chipgaodn/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/chipgaodn/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

A practical AI workflow formula that automates daily Solana market research
and alerting — named sources, real thresholds, an ordered daily loop, and
alert routing with dedup. Entry for the
[make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

## Run

```sh
python3 main.py
```

`main.py` writes the formula (549 characters) to `/output/entry.txt` and
prints it verbatim. Two runs are byte-identical — the text is hardcoded,
with no time, randomness, network, or input.

## The formula

> DAILY SOLANA RESEARCH LOOP (UTC). 00:00 pull Birdeye price+volume,
> Jupiter quotes, Helius webhooks (whale wallets), SolanaFM flows, X lists
> + LunarCrush sentiment. 00:15 score: 24h volume vs 7d median, whale
> inflow, funding, momentum. ALERT if volume >3x median, whale inflow
> >$250k/h, price +/-8%/h, sentiment swing >30pts. Route
> critical->PagerDuty, watch->Telegram; dedup (token,signal,4h), 30-min
> cooldown; 18:00 digest. FAIL-SAFE: stale feed >10min -> retry 3x then
> 'DATA STALE' alert; backoff on 429s; quiet Sunday = digest only, never
> silent.

See [THINKING.md](THINKING.md) for the reasoning behind the design.
