#!/usr/bin/env python3
"""Daily Solana Research Formula — program/v1 entry.

Writes the formula to /output/entry.txt and prints it verbatim.
Deterministic: hardcoded text, no time, randomness, network, or input.
"""

import os

FORMULA = (
    "DAILY SOLANA RESEARCH LOOP (UTC). 00:00 pull Birdeye price+volume, "
    "Jupiter quotes, Helius webhooks (whale wallets), SolanaFM flows, "
    "X lists + LunarCrush sentiment. 00:15 score: 24h volume vs 7d median, "
    "whale inflow, funding, momentum. ALERT if volume >3x median, whale "
    "inflow >$250k/h, price +/-8%/h, sentiment swing >30pts. Route "
    "critical->PagerDuty, watch->Telegram; dedup (token,signal,4h), "
    "30-min cooldown; 18:00 digest. FAIL-SAFE: stale feed >10min -> retry "
    "3x then 'DATA STALE' alert; backoff on 429s; quiet Sunday = digest "
    "only, never silent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA, end="")


if __name__ == "__main__":
    main()
