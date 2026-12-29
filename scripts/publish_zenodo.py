#!/usr/bin/env python3
"""Package and upload celeb-db.com's 27 CC BY-SA 4.0 CSV datasets to Zenodo for an official DOI.

Reads ZENODO_ACCESS_TOKEN from environment or /home/riyo/.celebdb/secrets/zenodo.env (never hardcoded).
By default creates a verifiable Zenodo draft deposition; pass --publish only when ready to mint a permanent DOI.
Usage:
  python3 scripts/publish_zenodo.py [--sandbox] [--publish] [--dry-run]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
STAGE_DIR = Path("/mnt/hdd/claude_work/zenodo-stage")
SECRET_FILE = Path("/home/riyo/.celebdb/secrets/zenodo.env")


def load_token(sandbox: bool) -> str:
    env_keys = ("ZENODO_SANDBOX_TOKEN", "ZENODO_ACCESS_TOKEN") if sandbox else ("ZENODO_ACCESS_TOKEN",)
    for k in env_keys:
        v = os.environ.get(k, "").strip()
        if v:
            return v
    if SECRET_FILE.is_file():
        for line in SECRET_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                k, v = line.split("=", 1)
                if k.strip() in env_keys:
                    val = v.strip().strip('"').strip("'")
                    if val:
                        return val
            elif not sandbox:
                return line
    raise RuntimeError(f"Missing ZENODO_ACCESS_TOKEN env var and {SECRET_FILE}")


def build_archive(version: str) -> tuple[Path, str, int]:
    dp = json.loads((REPO_ROOT / "datapackage.json").read_text(encoding="utf-8"))
    STAGE_DIR.mkdir(parents=True, exist_ok=True)
    zip_path = STAGE_DIR / f"celebdb-open-datasets-{version}.zip"
    members: list[Path] = []
    for top in ("README.md", "README.ja.md", "LICENSE", "CITATION.cff", "datapackage.json"):
        p = REPO_ROOT / top
        if p.is_file():
            members.append(p)
    csv_count = 0
    for res in dp["resources"]:
        p = REPO_ROOT / res["path"]
        if not p.is_file() or p.stat().st_size == 0:
            raise FileNotFoundError(f"Missing or empty CSV: {p}")
        members.append(p)
        csv_count += 1

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in members:
            zf.write(p, arcname=str(p.relative_to(REPO_ROOT)))
    sha256 = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    return zip_path, sha256, csv_count


def api_json(url: str, token: str, method: str = "GET", payload: dict | None = None) -> dict:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": f"Bearer {token}",
        "User-Agent": "celebdb-publisher/1.0",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"Zenodo HTTP {e.code} on {method} {url}: {err_body[:400]}") from e


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sandbox", action="store_true", help="Use sandbox.zenodo.org")
    parser.add_argument("--publish", action="store_true", help="Mint permanent DOI immediately (irreversible)")
    parser.add_argument("--dry-run", action="store_true", help="Build archive and validate metadata only")
    args = parser.parse_args()

    meta_doc = json.loads((REPO_ROOT / "zenodo.json").read_text(encoding="utf-8"))
    meta = meta_doc.get("metadata") or {}
    for req_field in ("title", "upload_type", "description", "creators", "license", "version"):
        if not meta.get(req_field):
            raise ValueError(f"zenodo.json missing required metadata.{req_field}")

    zip_path, sha256, csv_count = build_archive(str(meta["version"]))
    print(
        f"PACKAGED {zip_path.name} ({zip_path.stat().st_size:,} bytes, {csv_count} CSVs, "
        f"sha256={sha256[:16]}...) title={meta['title']!r}"
    )
    if args.dry_run:
        print("DRY_RUN_OK")
        return 0

    token = load_token(args.sandbox)
    base = "https://sandbox.zenodo.org/api" if args.sandbox else "https://zenodo.org/api"

    dep = api_json(f"{base}/deposit/depositions", token, method="POST", payload={})
    dep_id = dep["id"]
    bucket_url = dep["links"]["bucket"]
    print(f"CREATED_DEPOSITION id={dep_id}")

    # Upload zip binary to Zenodo bucket
    put_req = urllib.request.Request(
        f"{bucket_url}/{zip_path.name}",
        data=zip_path.read_bytes(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/zip",
            "User-Agent": "celebdb-publisher/1.0",
        },
        method="PUT",
    )
    with urllib.request.urlopen(put_req, timeout=120) as resp:
        up = json.loads(resp.read().decode("utf-8"))
        print(f"UPLOADED checksum={up.get('checksum')} size={up.get('size')}")

    api_json(f"{base}/deposit/depositions/{dep_id}", token, method="PUT", payload=meta_doc)
    print(f"METADATA_UPDATED id={dep_id} draft_url={dep.get('links', {}).get('html')}")

    if args.publish:
        pub = api_json(f"{base}/deposit/depositions/{dep_id}/actions/publish", token, method="POST", payload={})
        print(f"PUBLISHED doi={pub.get('doi')} record_url={pub.get('links', {}).get('record_html')}")
    else:
        print("DRAFT_READY (pass --publish to mint permanent DOI)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
