#!/usr/bin/env python3
"""
Sync ChinaRailGrid China Railway & Power Equipment Standards Crosswalk
to Hugging Face Datasets and Kaggle Public Datasets.

Credentials are NEVER stored in this repository. They are loaded at runtime
from environment variables (HF_TOKEN / KAGGLE_API_TOKEN) or optional local
token files passed via --hf-token-file / --kaggle-token-file.

Usage:
  python scripts/sync_mirrors.py --dry-run
  python scripts/sync_mirrors.py --hf --kaggle --tag v2026.12.1 --message "Quarterly update"
"""

import argparse
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
HF_REPO_ID = "chinarailgrid/china-railway-power-standards-crosswalk"
KAGGLE_DATASET_SLUG = "chinarailgrid/china-railway-and-power-standards-crosswalk"

HF_YAML_HEADER = """---
pretty_name: China Railway & Power Equipment Standards Crosswalk
license: cc-by-4.0
language:
  - en
  - zh
size_categories:
  - n<1K
task_categories:
  - text-retrieval
  - question-answering
tags:
  - railway
  - power-grid
  - engineering
  - technical-standards
  - iec
  - en-standards
  - crcc
  - procurement
  - crosswalk
  - infrastructure
  - industrial-b2b
configs:
  - config_name: standards_crosswalk
    default: true
    data_files:
      - split: train
        path: data/standards_crosswalk.csv
  - config_name: standards_hubs
    data_files:
      - split: train
        path: data/standards_hubs.csv
  - config_name: flagship_procurement_guides
    data_files:
      - split: train
        path: data/flagship_procurement_guides.csv
  - config_name: manufacturing_hubs
    data_files:
      - split: train
        path: data/manufacturing_hubs.csv
  - config_name: equipment_taxonomy
    data_files:
      - split: train
        path: data/equipment_taxonomy.csv
---

"""

HF_QUICKSTART_FOOTER = """
## Loading with `datasets` (Python)

```python
from datasets import load_dataset

crosswalk = load_dataset("chinarailgrid/china-railway-power-standards-crosswalk", "standards_crosswalk", split="train")
hubs = load_dataset("chinarailgrid/china-railway-power-standards-crosswalk", "standards_hubs", split="train")
```

Maintained by [ChinaRailGrid](https://www.chinarailgrid.com/) · Powered by [isot.si](https://isot.si/) (websites, engineering tools, and verified corpora).
"""


def load_secret(env_var: str, token_file: str | None) -> str:
    val = os.environ.get(env_var, "").strip()
    if val:
        return val
    if token_file:
        p = Path(token_file)
        if p.exists():
            return p.read_text(encoding="utf-8").strip()
    raise RuntimeError(f"Missing credential: set {env_var} or pass token file path")


def sync_huggingface(tag: str | None, message: str, dry_run: bool, token_file: str | None) -> None:
    token = load_secret("HF_TOKEN", token_file)
    if dry_run:
        print(f"[DRY-RUN] Hugging Face -> {HF_REPO_ID} (tag={tag}, token_loaded={len(token) > 10})")
        return

    from huggingface_hub import HfApi

    api = HfApi(token=token)
    with tempfile.TemporaryDirectory(prefix="crg_hf_") as tmp:
        stage = Path(tmp) / "stage"
        shutil.copytree(REPO_ROOT, stage, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
        orig_readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        (stage / "README.md").write_text(
            HF_YAML_HEADER + orig_readme.rstrip() + "\n" + HF_QUICKSTART_FOOTER,
            encoding="utf-8",
            newline="\n",
        )
        api.create_repo(repo_id=HF_REPO_ID, repo_type="dataset", private=False, exist_ok=True)
        commit = api.upload_folder(
            folder_path=str(stage),
            repo_id=HF_REPO_ID,
            repo_type="dataset",
            commit_message=message,
        )
        print(f"[OK] Hugging Face uploaded: {commit.commit_url}")
        if tag:
            api.create_tag(
                repo_id=HF_REPO_ID,
                repo_type="dataset",
                tag=tag,
                tag_message=message,
                exist_ok=True,
            )
            print(f"[OK] Hugging Face tag set: {tag}")


def sync_kaggle(message: str, dry_run: bool, token_file: str | None) -> None:
    token = load_secret("KAGGLE_API_TOKEN", token_file)
    if dry_run:
        print(f"[DRY-RUN] Kaggle -> {KAGGLE_DATASET_SLUG} (token_loaded={len(token) > 10})")
        return

    os.environ["KAGGLE_API_TOKEN"] = token
    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()
    with tempfile.TemporaryDirectory(prefix="crg_kaggle_") as tmp:
        stage = Path(tmp) / "stage"
        shutil.copytree(REPO_ROOT, stage, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
        meta_dir = Path(tmp) / "meta"
        meta_dir.mkdir(parents=True, exist_ok=True)
        meta_path = Path(api.dataset_metadata(KAGGLE_DATASET_SLUG, str(meta_dir)))
        raw = json.loads(meta_path.read_text(encoding="utf-8"))
        info = raw.get("info") or raw
        # Prepare flat dataset-metadata.json expected by dataset_create_version
        flat = {
            "id": KAGGLE_DATASET_SLUG,
            "title": info.get("title", "China Railway & Power Standards Crosswalk"),
            "subtitle": info.get("subtitle", ""),
            "description": info.get("description", ""),
            "isPrivate": False,
            "licenses": info.get("licenses", [{"name": "Attribution 4.0 International (CC BY 4.0)"}]),
            "keywords": info.get("keywords", ["engineering", "transportation", "energy", "tabular", "business"]),
        }
        (stage / "dataset-metadata.json").write_text(
            json.dumps(flat, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        res = api.dataset_create_version(
            folder=str(stage),
            version_notes=message,
            dir_mode="zip",
            quiet=False,
        )
        print(f"[OK] Kaggle version published: {getattr(res, 'url', KAGGLE_DATASET_SLUG)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync ChinaRailGrid standards dataset mirrors")
    parser.add_argument("--hf", action="store_true", help="Sync to Hugging Face Datasets")
    parser.add_argument("--kaggle", action="store_true", help="Sync new version to Kaggle")
    parser.add_argument("--tag", default=None, help="Optional release tag for Hugging Face (e.g. v2027.03.1)")
    parser.add_argument("--message", default="Quarterly dataset sync from GitHub", help="Commit / version message")
    parser.add_argument("--hf-token-file", default=None, help="Optional path to Hugging Face token file")
    parser.add_argument("--kaggle-token-file", default=None, help="Optional path to Kaggle API token file")
    parser.add_argument("--dry-run", action="store_true", help="Verify credentials and targets without uploading")
    args = parser.parse_args()

    if not args.hf and not args.kaggle:
        args.hf = True
        args.kaggle = True

    if args.hf:
        sync_huggingface(args.tag, args.message, args.dry_run, args.hf_token_file)
    if args.kaggle:
        sync_kaggle(args.message, args.dry_run, args.kaggle_token_file)
    return 0


if __name__ == "__main__":
    sys.exit(main())
