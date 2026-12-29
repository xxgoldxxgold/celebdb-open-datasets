#!/usr/bin/env python3
"""Sync all 27 live CSV statistical datasets from celeb-db/dist and generate datapackage.json."""
from __future__ import annotations

import csv
import datetime as dt
import json
from pathlib import Path

CELEBDB_DIST = Path("/home/riyo/celebdb/dist")
REPO_ROOT = Path(__file__).resolve().parent.parent

DATASETS = [
    ("en/birthdays.csv", "en/birthday/rankings/birthdays.csv", "Celebrity Birthdays Ranking (366 Days, EN)", 6),
    ("en/deaths.csv", "en/died/rankings/deaths.csv", "Celebrity Deaths by Year (1989-2026, EN)", 5),
    ("en/death-days.csv", "en/died-on/rankings/death-days.csv", "Celebrity Death Anniversaries Ranking (366 Days, EN)", 6),
    ("en/heights.csv", "en/stats/heights/heights.csv", "Celebrity Height Distribution by 10cm Band (EN)", 6),
    ("en/awards.csv", "en/stats/awards/awards.csv", "Celebrity Major Awards Ranking (20 Awards, EN)", 6),
    ("en/countries.csv", "en/stats/countries/countries.csv", "Celebrity Countries & Regions Ranking (EN)", 5),
    ("en/occupations.csv", "en/stats/occupations/occupations.csv", "Celebrity Occupations Ranking (EN)", 5),
    ("en/universities.csv", "en/stats/universities/universities.csv", "Celebrity Universities Ranking (EN)", 5),
    ("en/born-decades.csv", "en/stats/born-decades/born-decades.csv", "Celebrity Birth Decades Ranking (EN)", 5),
    ("en/zodiac.csv", "en/stats/zodiac/zodiac.csv", "Celebrity Zodiac Signs Ranking (EN)", 5),
    ("en/chinese-zodiac.csv", "en/chinese-zodiac/chinese-zodiac.csv", "Celebrity Chinese Zodiac Counts & 2027 Year of the Goat (EN)", 9),
    ("en/age-milestones.csv", "en/age-milestones/age-milestones.csv", "2027 Celebrity Age Milestones — Living Profiles Turning 20 to 90 (EN)", 7),
    ("en/anniversaries.csv", "en/anniversaries/anniversaries.csv", "2027 Celebrity Birth & Death Anniversaries Summary (EN)", 8),
    ("ja/birthdays.csv", "jp/統計/誕生日/birthdays.csv", "有名人の誕生日ランキング（全366日・日本語版）", 6),
    ("ja/deaths.csv", "jp/統計/没年/deaths.csv", "有名人の没年別統計（1989年〜2026年・日本語版）", 5),
    ("ja/death-days.csv", "jp/統計/命日/death-days.csv", "有名人の命日ランキング（全366日・日本語版）", 6),
    ("ja/heights.csv", "jp/統計/身長/heights.csv", "有名人の身長階級別統計（日本語版）", 6),
    ("ja/awards.csv", "jp/統計/受賞/awards.csv", "有名人の主要賞別受賞者数ランキング（20賞・日本語版）", 6),
    ("ja/prefectures.csv", "jp/統計/出身地/prefectures.csv", "日本出身有名人の都道府県別ランキング（上位30・日本語版）", 5),
    ("ja/universities.csv", "jp/統計/出身大学/universities.csv", "有名人の出身大学ランキング（上位30・日本語版）", 5),
    ("ja/occupations.csv", "jp/統計/職業/occupations.csv", "有名人の職業別ランキング（上位30・日本語版）", 5),
    ("ja/eto.csv", "jp/統計/干支/eto.csv", "有名人の干支別分布（日本語版）", 5),
    ("ja/zodiac.csv", "jp/統計/星座/zodiac.csv", "有名人の星座別分布（日本語版）", 5),
    ("ja/born-decades.csv", "jp/統計/生まれ年代/born-decades.csv", "有名人の生まれ年代別分布（日本語版）", 5),
    ("ja/eras.csv", "jp/元号/eras.csv", "元号別（明治〜平成）和暦・西暦・満年齢早見表（日本語版）", 7),
    ("ja/age-milestones.csv", "jp/年齢/age-milestones.csv", "2027年の年齢・還暦・祝い年別 存命有名人集計（日本語版）", 9),
    ("ja/anniversaries.csv", "jp/周年/anniversaries.csv", "2027年の生誕周年・没後周年・新成人集計（日本語版）", 8),
]


def copy_clean_csv(src: Path, dst: Path, expected_cols: int) -> tuple[list[str], int]:
    if not src.exists():
        raise FileNotFoundError(f"Missing source CSV: {src}")
    text = src.read_text(encoding="utf-8-sig")
    dst.parent.mkdir(parents=True, exist_ok=True)
    # Write clean UTF-8 without BOM so pandas, csv, awk, and R read column 1 cleanly.
    dst.write_text(text.replace("\r\n", "\n"), encoding="utf-8")
    with dst.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.reader(fh))
    if len(rows) < 2:
        raise ValueError(f"CSV has no data rows: {dst}")
    hdr = rows[0]
    if len(hdr) != expected_cols:
        raise ValueError(f"Expected {expected_cols} columns in {dst}, got {len(hdr)}: {hdr}")
    for i, r in enumerate(rows[1:], 1):
        if len(r) != expected_cols:
            raise ValueError(f"Row {i} in {dst} has {len(r)} cols != {expected_cols}")
    return hdr, len(rows) - 1


def infer_type(col_name: str) -> str:
    low = col_name.lower()
    if low in {"rank", "order", "month", "day", "year", "people", "profiles", "living profiles", "japan-origin profiles", "from japan", "median age", "target year", "age", "years", "reference year", "順位", "月", "日", "年", "西暦", "対象年", "満年齢", "年数", "基準年", "人数", "収録人数", "存命人数", "うち日本出身", "亡くなった人数", "没年齢の中央値"}:
        return "integer"
    if "%" in col_name or "mean" in low or "平均" in col_name or "割合" in col_name:
        return "number"
    if "url" in low or "所在地" in col_name:
        return "string"
    return "string"


def main() -> None:
    resources = []
    for rel_dst, rel_src, title, ncols in DATASETS:
        src = CELEBDB_DIST / rel_src
        dst = REPO_ROOT / "data" / rel_dst
        hdr, nrows = copy_clean_csv(src, dst, ncols)
        resources.append({
            "name": rel_dst.replace("/", "_").removesuffix(".csv"),
            "path": f"data/{rel_dst}",
            "title": title,
            "format": "csv",
            "mediatype": "text/csv",
            "encoding": "utf-8",
            "rows": nrows,
            "schema": {"fields": [{"name": c, "type": infer_type(c)} for c in hdr]},
        })
        print(f"Synced data/{rel_dst} ({nrows} rows, {len(hdr)} cols)")

    profile_count = "50,911"
    idx_en = CELEBDB_DIST / "assets" / "index-en.json"
    if idx_en.is_file():
        try:
            profile_count = f"{len(json.loads(idx_en.read_text(encoding='utf-8'))):,}"
        except Exception:
            pass
    pkg = {
        "profile": "tabular-data-package",
        "name": "celebdb-open-datasets",
        "title": "celeb-db.com Open Statistical Datasets",
        "homepage": "https://celeb-db.com/en/stats/",
        "version": dt.date.today().isoformat(),
        "licenses": [{"name": "CC-BY-SA-4.0", "path": "https://creativecommons.org/licenses/by-sa/4.0/"}],
        "sources": [{"title": f"celeb-db.com ({profile_count} profiles)", "path": "https://celeb-db.com/en/about/"}],
        "resources": resources,
    }
    (REPO_ROOT / "datapackage.json").write_text(
        json.dumps(pkg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Wrote datapackage.json with {len(resources)} resources")


if __name__ == "__main__":
    main()
