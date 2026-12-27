#!/usr/bin/env python3
"""Quick demonstration reading the celeb-db open CSV statistical datasets."""
from __future__ import annotations

import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def read_csv(rel_path: str) -> list[dict[str, str]]:
    with (DATA_DIR / rel_path).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> None:
    awards = read_csv("en/awards.csv")
    print("Top 5 major awards:")
    for row in awards[:5]:
        print(f"  #{row['Rank']} {row['Award']}: {row['People']} ({row['From Japan']} from Japan)")

    heights = read_csv("en/heights.csv")
    total_h = sum(int(r["People"]) for r in heights)
    print(f"\nHeight bands ({total_h:,} profiles):")
    for row in heights:
        print(f"  {row['Band']}: {row['People']} people (mean {row['Mean cm']} cm)")

    bdays = read_csv("ja/birthdays.csv")
    print(f"\nMost & least common birthdays across {len(bdays)} days:")
    print("  Top 1:", bdays[0]["月"] + "月" + bdays[0]["日"] + "日 ->", bdays[0]["人数"] + "名")
    print("  Bottom 1:", bdays[-1]["月"] + "月" + bdays[-1]["日"] + "日 ->", bdays[-1]["人数"] + "名")


if __name__ == "__main__":
    main()
