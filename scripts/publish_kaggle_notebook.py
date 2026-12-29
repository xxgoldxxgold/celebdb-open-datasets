#!/usr/bin/env python3
"""Build, validate, and publish the celeb-db 2027 EDA Kaggle Notebook.

Reads KAGGLE_API_TOKEN from environment or ~/.kaggle/access_token (never hardcoded).
Note: Kaggle requires one-time SMS phone verification on the account to publish public notebooks;
pass --private to upload and execute privately on Kaggle cloud to verify all cells run cleanly.
Usage:
  /mnt/hdd/claude_work/kaggle-venv/bin/python scripts/publish_kaggle_notebook.py [--private] [--dry-run]
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

from kaggle_eda_cells import build_notebook

REPO_ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_DIR = REPO_ROOT / "examples" / "kaggle-eda"
KERNEL_SLUG = "celeb-db-2027-open-statistics-eda"
DATASET_SLUG = "celeb-db-open-statistical-datasets"
TOKEN_FILE = Path("/home/riyo/.kaggle/access_token")


def load_token() -> str:
    tok = os.environ.get("KAGGLE_API_TOKEN", "").strip()
    if tok:
        return tok
    if TOKEN_FILE.is_file():
        return TOKEN_FILE.read_text(encoding="utf-8").strip()
    raise RuntimeError(f"Missing KAGGLE_API_TOKEN env var and {TOKEN_FILE}")


def validate_locally(nb: dict) -> None:
    code_blocks = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]
    full_code = "\n\n".join(code_blocks)
    compile(full_code, "<kaggle_eda_notebook>", "exec")
    en_dir = REPO_ROOT / "data" / "en"
    names = sorted(set(re.findall(r"load_en\('([^']+)'\)", full_code)))
    for name in names:
        p = en_dir / f"{name}.csv"
        if not p.is_file():
            raise FileNotFoundError(f"Notebook references missing CSV: {p}")
        with p.open(encoding="utf-8-sig") as fh:
            hdr = next(csv.reader(fh))
        assert len(hdr) >= 4, f"Unexpected header in {p}: {hdr}"
    print(f"LOCAL_SYNTAX_AND_SCHEMA_OK: {len(code_blocks)} code cells, {len(names)} CSVs verified")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--private", action="store_true", help="Push as private notebook")
    parser.add_argument("--owner", default="ryohase3")
    args = parser.parse_args()

    NOTEBOOK_DIR.mkdir(parents=True, exist_ok=True)
    nb = build_notebook()
    nb_path = NOTEBOOK_DIR / f"{KERNEL_SLUG}.ipynb"
    nb_path.write_text(json.dumps(nb, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    meta = {
        "id": f"{args.owner}/{KERNEL_SLUG}",
        "title": "celeb-db 2027 Open Statistics EDA",
        "code_file": nb_path.name,
        "language": "python",
        "kernel_type": "notebook",
        "is_private": bool(args.private),
        "enable_gpu": False,
        "enable_tpu": False,
        "enable_internet": False,
        "dataset_sources": [f"{args.owner}/{DATASET_SLUG}"],
        "competition_sources": [],
        "kernel_sources": [],
        "model_sources": [],
    }
    (NOTEBOOK_DIR / "kernel-metadata.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"WROTE {nb_path} ({len(nb['cells'])} cells, private={args.private})")
    validate_locally(nb)
    if args.dry_run:
        print("DRY_RUN_OK")
        return 0

    os.environ["KAGGLE_API_TOKEN"] = load_token()
    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()
    owner = api.config_values.get(api.CONFIG_NAME_USER) or args.owner
    meta["id"] = f"{owner}/{KERNEL_SLUG}"
    meta["dataset_sources"] = [f"{owner}/{DATASET_SLUG}"]
    (NOTEBOOK_DIR / "kernel-metadata.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    try:
        resp = api.kernels_push(str(NOTEBOOK_DIR))
    except Exception as exc:
        body = getattr(getattr(exc, "response", None), "text", "")
        print(f"KAGGLE_PUSH_ERR: {exc} {body[:400]}", file=sys.stderr)
        return 1

    print("KAGGLE_PUSH_RESP:", resp)
    ref = f"{owner}/{KERNEL_SLUG}"
    for i in range(30):
        st = api.kernels_status(ref)
        status_str = str(getattr(st, "status", st)).lower()
        print(f"KERNEL_STATUS[{i}]: {st}")
        if "complete" in status_str:
            break
        if "error" in status_str or "cancel" in status_str:
            return 1
        time.sleep(5)

    if not args.private:
        url = f"https://www.kaggle.com/code/{ref}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read().decode("utf-8", errors="ignore")
            print(f"LIVE_KERNEL_URL HTTP {r.getcode()} ({len(body)} bytes): {url}")
            if r.getcode() != 200:
                return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
