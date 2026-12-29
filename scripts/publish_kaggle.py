#!/usr/bin/env python3
"""Stage and publish celeb-db.com's 27 CC BY-SA 4.0 CSV datasets to Kaggle.

Reads KAGGLE_API_TOKEN from the environment or ~/.kaggle/access_token (never hardcoded).
Usage:
  /mnt/hdd/claude_work/kaggle-venv/bin/python scripts/publish_kaggle.py [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import time
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
STAGE_DIR = Path("/mnt/hdd/claude_work/kaggle-stage")
TOKEN_FILE = Path("/home/riyo/.kaggle/access_token")
DATASET_SLUG = "celeb-db-open-statistical-datasets"

FIELD_DESCRIPTIONS = {
    "Rank": "1-based rank ordered by descending profile count.",
    "Month": "Calendar month number (1-12).",
    "Day": "Calendar day of month (1-31).",
    "Year": "Calendar year (CE).",
    "People": "Number of distinct celeb-db.com profiles in this group.",
    "From Japan": "Subset of profiles whose recorded origin/country is Japan.",
    "Share (%)": "Percentage share of all recorded profiles in this dataset.",
    "Median Age": "Median age (years) at death or snapshot for profiles with known birth dates.",
    "Mean Height (cm)": "Arithmetic mean recorded height in centimeters.",
    "Median Height (cm)": "Median recorded height in centimeters.",
    "Height Band": "10 cm height bucket (e.g. 170-179 cm).",
    "Award": "Curated international or Japanese award name.",
    "Country": "Recorded country or origin group.",
    "Occupation": "Multi-label occupation category.",
    "University": "Recorded alma mater / university name.",
    "Decade": "Birth decade (e.g. 1980s).",
    "Sign": "Western zodiac sign.",
    "Chinese Zodiac": "12-year Chinese zodiac / Eto animal.",
    "Milestone": "2027 target age milestone (e.g. turning 60 / Kanreki).",
    "Birth Year": "Birth year corresponding to the 2027 milestone.",
    "Anniversary": "2027 anniversary category (birth or death milestone).",
    "Target Year": "Origin birth or death year for the 2027 anniversary.",
    "Directory URL": "Live canonical celeb-db.com directory URL for this row.",
    "順位": "収録人数順の順位（1始まり）。",
    "月": "月（1〜12）。",
    "日": "日（1〜31）。",
    "年": "西暦年。",
    "人数": "celeb-db.com 収録人数。",
    "日本出身": "日本出身プロフィールの人数。",
    "割合(%)": "対象集合に対する構成比（%）。",
    "年齢中央値": "生年判明プロフィールの中央年齢。",
    "URL": "対応する celeb-db.com 公開ページURL。",
}


def load_token() -> str:
    tok = os.environ.get("KAGGLE_API_TOKEN", "").strip()
    if tok:
        return tok
    if TOKEN_FILE.is_file():
        return TOKEN_FILE.read_text(encoding="utf-8").strip()
    raise RuntimeError(f"Missing KAGGLE_API_TOKEN env var and {TOKEN_FILE}")


def build_description(readme_text: str) -> str:
    desc = readme_text.replace("`data/en/", "`en_").replace("`data/ja/", "`ja_")
    desc = desc.replace("(`data/en/`, 13 CSVs)", "(`en_*.csv`, 13 CSVs)")
    desc = desc.replace("(`data/ja/`, 14 CSVs)", "(`ja_*.csv`, 14 CSVs)")
    extra = (
        "\n\n## Additional Live Resources on celeb-db.com\n\n"
        "- **Interactive Celebrity Match Finder (49,565+ profiles)**: "
        "[celeb-db.com/en/celebrity-match/](https://celeb-db.com/en/celebrity-match/) · "
        "[日本語版](https://celeb-db.com/jp/%E5%90%8C%E3%81%98%E6%9C%89%E5%90%8D%E4%BA%BA/) · "
        "[简体中文版](https://celeb-db.com/zh/%E5%90%8C%E6%AC%BE%E5%90%8D%E4%BA%BA/)\n"
        "- **Long-form Biographical Features (1,000 JP + 1,000 EN + 862 ZH stories)**: "
        "[EN Stories](https://celeb-db.com/en/story/) · "
        "[日本語の読み物](https://celeb-db.com/jp/%E8%AA%AD%E3%81%BF%E7%89%A9/) · "
        "[人物故事](https://celeb-db.com/zh/%E6%95%85%E4%BA%8B/)\n"
        "- **Daily Atom Feeds**: "
        "[EN Feed](https://celeb-db.com/en/feed.xml) · "
        "[JP Feed](https://celeb-db.com/jp/feed.xml) · "
        "[ZH Feed](https://celeb-db.com/zh/feed.xml)\n"
        "- **GitHub Mirror & Citation Metadata (`CITATION.cff`, `datapackage.json`)**: "
        "[github.com/xxgoldxxgold/celebdb-open-datasets](https://github.com/xxgoldxxgold/celebdb-open-datasets)\n"
    )
    return desc + extra


def stage_files(owner_slug: str) -> Path:
    if STAGE_DIR.exists():
        shutil.rmtree(STAGE_DIR)
    STAGE_DIR.mkdir(parents=True, exist_ok=True)

    dp = json.loads((REPO_ROOT / "datapackage.json").read_text(encoding="utf-8"))
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")

    kaggle_resources = []
    flat_dp_resources = []

    for res in dp["resources"]:
        src_rel = res["path"]  # e.g. data/en/birthdays.csv
        src_path = REPO_ROOT / src_rel
        if not src_path.is_file():
            raise FileNotFoundError(f"Expected CSV missing: {src_path}")
        parts = Path(src_rel).parts  # ('data', 'en', 'birthdays.csv')
        flat_name = f"{parts[1]}_{parts[2]}"
        shutil.copy2(src_path, STAGE_DIR / flat_name)

        fields = []
        for f in res.get("schema", {}).get("fields", []):
            fname = f["name"]
            ftype = f.get("type", "string")
            fdesc = FIELD_DESCRIPTIONS.get(
                fname, f"Column '{fname}' in {res.get('title', flat_name)}."
            )
            fields.append({"name": fname, "type": ftype, "description": fdesc})

        rows = res.get("rows")
        title = res.get("title", flat_name)
        desc = f"{title} ({rows} rows, CC BY-SA 4.0 aggregate statistics from celeb-db.com)."
        kaggle_resources.append(
            {
                "path": flat_name,
                "description": desc,
                "schema": {"fields": fields},
            }
        )

        dp_copy = dict(res)
        dp_copy["path"] = flat_name
        flat_dp_resources.append(dp_copy)

    # Include Frictionless Data Package JSON with matching flat filenames
    flat_dp = dict(dp)
    flat_dp["resources"] = flat_dp_resources
    (STAGE_DIR / "datapackage.json").write_text(
        json.dumps(flat_dp, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    kaggle_resources.append(
        {
            "path": "datapackage.json",
            "description": "Frictionless Tabular Data Package schema covering all 27 CSV tables.",
        }
    )

    # Remove datapackage.json from Kaggle resources (Kaggle uploads CSVs cleanly)
    kaggle_resources = [r for r in kaggle_resources if r["path"].endswith(".csv")]

    metadata = {
        "id": f"{owner_slug}/{DATASET_SLUG}",
        "title": "50,911 Celebrities Open Statistics (27 CSVs)",
        "subtitle": "27 clean CC BY-SA 4.0 CSV aggregate datasets from celeb-db.com",
        "description": build_description(readme),
        "isPrivate": False,
        "licenses": [{"name": "CC-BY-SA-4.0"}],
        "keywords": [
            "demographics",
            "arts and entertainment",
            "tabular",
            "japan",
            "data visualization",
        ],
        "resources": kaggle_resources,
    }
    (STAGE_DIR / "dataset-metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return STAGE_DIR


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument(
        "--version-notes",
        default="Automated sync of 27 CC BY-SA 4.0 CSV statistical datasets from celeb-db.com",
    )
    args = parser.parse_args()

    os.environ["KAGGLE_API_TOKEN"] = load_token()
    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()
    owner_slug = api.config_values.get(api.CONFIG_NAME_USER)
    if not owner_slug:
        raise RuntimeError("Could not resolve Kaggle username from API token")

    stage_dir = stage_files(owner_slug)
    ref = f"{owner_slug}/{DATASET_SLUG}"
    csv_count = len(list(stage_dir.glob("*.csv")))
    print(f"STAGED {csv_count} CSVs + datapackage.json -> {stage_dir} (ref={ref})")

    if args.dry_run:
        print("DRY_RUN_OK")
        return 0

    exists = False
    try:
        st = api.dataset_status(ref)
        if st:
            exists = True
    except Exception:
        exists = False

    if exists:
        print(f"Dataset {ref} exists -> publishing new version...")
        resp = api.dataset_create_version(
            str(stage_dir),
            version_notes=args.version_notes,
            quiet=False,
            convert_to_csv=False,
            delete_old_versions=False,
            dir_mode="skip",
        )
    else:
        print(f"Creating new public dataset {ref}...")
        resp = api.dataset_create_new(
            str(stage_dir),
            public=True,
            quiet=False,
            convert_to_csv=False,
            dir_mode="skip",
        )

    print("API_RESPONSE:", resp)
    if getattr(resp, "error", None):
        print("ERROR:", resp.error, file=sys.stderr)
        return 1

    # Poll until dataset status is ready (up to 90s)
    status = None
    for i in range(18):
        try:
            status = api.dataset_status(ref)
            print(f"STATUS[{i}]: {status}")
            if str(status).lower() == "ready":
                break
            if str(status).lower() == "error":
                return 1
        except Exception as exc:
            print(f"STATUS_POLL[{i}] waiting: {exc}")
        time.sleep(5)

    # Push file + column descriptions, provenance, and update frequency
    from kagglesdk.datasets.types.dataset_api_service import ApiUpdateDatasetMetadataRequest
    from kagglesdk.datasets.types.dataset_types import (
        DatasetSettings,
        DatasetSettingsFile,
        DatasetSettingsFileColumn,
        SettingsLicense,
    )

    meta_json = json.loads((stage_dir / "dataset-metadata.json").read_text(encoding="utf-8"))
    settings = DatasetSettings()
    settings.title = meta_json["title"]
    settings.subtitle = meta_json["subtitle"]
    settings.description = meta_json["description"]
    settings.is_private = False
    settings.keywords = meta_json["keywords"]
    lic = SettingsLicense()
    lic.name = "CC-BY-SA-4.0"
    settings.licenses = [lic]
    settings.expected_update_frequency = "monthly"
    settings.user_specified_sources = (
        "celeb-db.com (https://celeb-db.com/en/about/) — multilingual biographical directory "
        "aggregating 50,911 profiles derived from Wikidata and Wikipedia under CC BY-SA 4.0."
    )
    ds_files = []
    for r in meta_json["resources"]:
        if not r["path"].endswith(".csv"):
            continue
        df = DatasetSettingsFile()
        df.name = r["path"]
        df.description = r.get("description", "")
        df.columns = []
        for f in r.get("schema", {}).get("fields", []):
            c = DatasetSettingsFileColumn()
            c.name = f["name"]
            c.description = f.get("description", "")
            df.columns.append(c)
        ds_files.append(df)
    settings.data = ds_files
    upd = ApiUpdateDatasetMetadataRequest()
    upd.owner_slug = owner_slug
    upd.dataset_slug = DATASET_SLUG
    upd.settings = settings
    with api.build_kaggle_client() as client:
        client.datasets.dataset_api_client.update_dataset_metadata(upd)

    url = f"https://www.kaggle.com/datasets/{ref}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        body = r.read().decode("utf-8", errors="ignore")
        print(f"LIVE_URL_CHECK HTTP {r.getcode()} ({len(body)} bytes): {url}")
        if r.getcode() != 200:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
