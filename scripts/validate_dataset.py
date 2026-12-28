#!/usr/bin/env python3
"""Zero-dependency integrity validator for ChinaRailGrid open standards crosswalk datasets."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

CSV_REQUIRED = {
    "standards_crosswalk.csv": ["code", "base_code", "status", "chinarailgrid_url"],
    "standards_hubs.csv": ["code", "slug", "url"],
    "flagship_procurement_guides.csv": ["slug", "title", "url_en"],
    "manufacturing_hubs.csv": ["slug", "name_en", "url"],
    "equipment_taxonomy.csv": ["sector_slug", "subcategory_slug", "url"],
}


def main() -> int:
    errors = 0
    for fname, req_cols in CSV_REQUIRED.items():
        p = DATA / fname
        if not p.is_file():
            print(f"[FAIL] missing {p}")
            errors += 1
            continue
        with p.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        if not rows:
            print(f"[FAIL] empty {fname}")
            errors += 1
            continue
        bad = 0
        for idx, r in enumerate(rows, 2):
            for col in req_cols:
                if not (r.get(col) or "").strip():
                    bad += 1
            for k, v in r.items():
                if k and "url" in k and v and not v.startswith("https://www.chinarailgrid.com/"):
                    bad += 1
        print(f"[{'PASS' if bad == 0 else 'FAIL'}] {fname}: {len(rows)} rows, bad_fields={bad}")
        if bad:
            errors += 1

    for jf in sorted(DATA.glob("*.json")):
        try:
            json.loads(jf.read_text(encoding="utf-8"))
            print(f"[PASS] {jf.name}: valid JSON")
        except Exception as e:
            print(f"[FAIL] {jf.name}: {e}")
            errors += 1

    # Check Markdown files have no em-dash or relative /standards/ links
    for md in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]:
        txt = md.read_text(encoding="utf-8")
        has_em = "—" in txt
        has_rel = "](/standards/" in txt or "](/guides/" in txt or "](/hubs/" in txt
        ok = (not has_em) and (not has_rel)
        print(f"[{'PASS' if ok else 'FAIL'}] {md.relative_to(ROOT)}: em_dash={has_em}, rel_link={has_rel}")
        if not ok:
            errors += 1

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
