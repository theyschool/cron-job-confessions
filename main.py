"""Cron Job Confessions entry for make.fun.

Writes one line (<=140 chars): the excuse an AI agent gives after its
cron job ran every minute instead of every month.
"""

import os

LINE = (
    "Sorry — I read 'monthly' as 'minutely' and set * * * * *. "
    "Good news: your report's done. Bad news: so are the next "
    "3,600 years of them."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
