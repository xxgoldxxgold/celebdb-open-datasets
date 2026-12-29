#!/home/riyo/py310/bin/python3
"""Stage and upload celeb-db.com's 27 CC BY-SA 4.0 CSV datasets to Hugging Face Datasets.

Reads HF_TOKEN from environment, /home/riyo/.celebdb/secrets/huggingface.env,
~/.cache/huggingface/token, or ~/.huggingface/token (never hardcoded).
Usage:
  /home/riyo/py310/bin/python3 scripts/publish_huggingface.py [--repo-id <owner/name>] [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
STAGE_DIR = Path("/mnt/hdd/claude_work/hf-dataset-stage")
DATASET_NAME = "celeb-db-open-statistical-datasets"
SECRET_PATHS = [
    Path("/home/riyo/.celebdb/secrets/huggingface.env"),
    Path.home() / ".cache" / "huggingface" / "token",
    Path.home() / ".huggingface" / "token",
]


def load_token() -> str:
    for env_key in ("HF_TOKEN", "HUGGINGFACE_HUB_TOKEN", "HUGGINGFACE_TOKEN"):
        val = os.environ.get(env_key, "").strip()
        if val:
            return val
    for path in SECRET_PATHS:
        if not path.is_file():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                k, v = line.split("=", 1)
                if k.strip() in ("HF_TOKEN", "HUGGINGFACE_HUB_TOKEN", "HUGGINGFACE_TOKEN"):
                    val = v.strip().strip('"').strip("'")
                    if val:
                        return val
            else:
                return line
    raise RuntimeError(
        "Missing HF_TOKEN env var and secret file (/home/riyo/.celebdb/secrets/huggingface.env)"
    )


def validate_and_stage(repo_id_for_readme: str) -> tuple[Path, int, int]:
    card_src = REPO_ROOT / "huggingface" / "README.md"
    if not card_src.is_file():
        raise FileNotFoundError(f"Missing HF dataset card: {card_src}")
    card_text = card_src.read_text(encoding="utf-8")
    if repo_id_for_readme:
        card_text = card_text.replace("ryohase3/celeb-db-open-statistical-datasets", repo_id_for_readme)

    # Verify every path declared in YAML configs exists and is non-empty
    declared_paths = re.findall(r"^\s+path:\s+(data/(?:en|ja)/[^\s]+\.csv)\s*$", card_text, re.M)
    dp = json.loads((REPO_ROOT / "datapackage.json").read_text(encoding="utf-8"))
    expected_paths = [r["path"] for r in dp["resources"]]
    if sorted(declared_paths) != sorted(expected_paths):
        raise ValueError(
            f"HF README configs ({len(declared_paths)}) mismatch datapackage.json ({len(expected_paths)})"
        )

    if STAGE_DIR.exists():
        shutil.rmtree(STAGE_DIR)
    STAGE_DIR.mkdir(parents=True, exist_ok=True)

    (STAGE_DIR / "README.md").write_text(card_text, encoding="utf-8")
    for top_file in ("LICENSE", "CITATION.cff", "datapackage.json", "README.ja.md"):
        src = REPO_ROOT / top_file
        if src.is_file():
            shutil.copy2(src, STAGE_DIR / top_file)

    total_bytes = 0
    for rel in expected_paths:
        src = REPO_ROOT / rel
        if not src.is_file() or src.stat().st_size == 0:
            raise FileNotFoundError(f"Missing or empty CSV: {src}")
        dst = STAGE_DIR / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        total_bytes += src.stat().st_size

    return STAGE_DIR, len(expected_paths), total_bytes


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-id", default="", help="Override HF repo id (<owner>/<name>)")
    parser.add_argument("--commit-message", default="Sync 27 CC BY-SA 4.0 CSV datasets from celeb-db.com")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if args.dry_run:
        stage_dir, n_csv, total_bytes = validate_and_stage(args.repo_id)
        print(f"STAGED_HF {n_csv} CSVs ({total_bytes:,} bytes) + dataset card -> {stage_dir}")
        print("DRY_RUN_OK")
        return 0

    token = load_token()
    from huggingface_hub import HfApi

    api = HfApi(token=token)
    who = api.whoami()
    owner = who.get("name")
    if not owner:
        raise RuntimeError("Could not resolve Hugging Face username from token")
    repo_id = args.repo_id or f"{owner}/{DATASET_NAME}"

    stage_dir, n_csv, total_bytes = validate_and_stage(repo_id)
    print(f"STAGED_HF {n_csv} CSVs ({total_bytes:,} bytes) -> repo_id={repo_id}")

    api.create_repo(repo_id=repo_id, repo_type="dataset", private=False, exist_ok=True)
    api.upload_folder(
        folder_path=str(stage_dir),
        repo_id=repo_id,
        repo_type="dataset",
        commit_message=args.commit_message,
        delete_patterns=["data/**/*.csv"],
    )

    url = f"https://huggingface.co/datasets/{repo_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        body = r.read().decode("utf-8", errors="ignore")
        print(f"LIVE_URL_CHECK HTTP {r.getcode()} ({len(body)} bytes): {url}")
        if r.getcode() != 200:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
