#!/usr/bin/env python3
"""
Deep Scout export ingester for the AI-DDP VC track.

Reads a Deep Scout CSV (or .xlsx, if `openpyxl` happens to be installed) export,
maps its columns by alias (knowledge/vc/deep-scout-field-map.json -- edit that
file, not this code, when the real export's headers are known), and applies the
Sourcing phase's mechanical filters in the fixed order the method requires:

    raw -> deduplicated -> geography -> scope -> freshness (flag only)

Design rules (from knowledge/vc/sourcing-playbook.md):
  * Nothing is silently dropped. Every removed record is written to
    kill-log.csv with a one-line reason; ambiguous records go to
    escalations.csv for a human.
  * Geography name/code matches are SUSPECTED only (bucketed with a reason),
    because a university-name heuristic is not proof of who owns the rights.
    A real `country` column, when present, is treated as firmer evidence.
  * Scope: biotech/therapeutic tags are killed; Health / AI-ML / Software are
    ESCALATED, never auto-killed, until a human confirms the sector mapping.
  * Everything here is Tier 4 / unverified. This script gathers; people verify.

Usage:
    python vc_deepscout_ingest.py <export.csv> --out <deal>/sourcing \
        [--map knowledge/vc/deep-scout-field-map.json] \
        [--confirmed-scope-map]  # only after a human confirmed the sector table
        [--max-age-years 6 --year-column date]

Standard library only (xlsx support needs openpyxl, otherwise save as CSV).
"""

import argparse
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MAP = REPO_ROOT / "knowledge" / "vc" / "deep-scout-field-map.json"


def norm(s) -> str:
    return re.sub(r"\s+", " ", str(s or "")).strip().lower()


def read_rows(path: Path) -> list[dict]:
    if path.suffix.lower() in (".xlsx", ".xlsm"):
        try:
            import openpyxl  # type: ignore
        except ImportError:
            raise SystemExit("Reading .xlsx needs openpyxl. Either `pip install openpyxl` or "
                             "save the sheet as CSV and pass that instead.")
        ws = openpyxl.load_workbook(path, read_only=True, data_only=True).active
        it = ws.iter_rows(values_only=True)
        header = [str(h or "").strip() for h in next(it)]
        return [dict(zip(header, ["" if v is None else str(v) for v in r])) for r in it]
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def map_columns(headers: list[str], fmap: dict) -> dict:
    """canonical field -> actual header (or None)."""
    by_norm = {norm(h): h for h in headers}
    out = {}
    for canon, aliases in fmap["fields"].items():
        out[canon] = next((by_norm[norm(a)] for a in aliases if norm(a) in by_norm), None)
    return out


def get(row: dict, cols: dict, canon: str) -> str:
    h = cols.get(canon)
    return (row.get(h) or "").strip() if h else ""


def word_match(needle: str, hay: str) -> bool:
    return re.search(r"(?<![a-z])" + re.escape(needle) + r"(?![a-z])", hay) is not None


def scope_verdict(row, cols, fmap, confirmed):
    sector = norm(get(row, cols, "sector"))
    sub = norm(get(row, cols, "subcategory"))
    title = norm(get(row, cols, "title"))
    kill_sectors = [norm(x) for x in fmap["scope_kill_sectors"]]
    kill_kw = [norm(x) for x in fmap["scope_kill_subcategory_keywords"]]
    esc_sectors = [norm(x) for x in fmap["scope_escalate_sectors"]]
    if sector in kill_sectors or any(k in sub or k in title for k in kill_kw):
        why = f"scope: biotech/therapeutic (sector='{sector}', sub='{sub}')"
        # A bio tag/keyword is a hard gate only once a human has confirmed the mapping.
        return ("kill" if confirmed else "escalate"), why
    if sector in esc_sectors:
        return "escalate", f"scope ambiguous: sector '{sector}' needs human confirmation"
    return "pass", ""


def geo_verdict(row, cols, fmap):
    country = norm(get(row, cols, "country"))
    if country and any(norm(c) == country or word_match(norm(c), country) for c in fmap["geo_excluded_countries"]):
        return "kill", f"geography: excluded country '{country}'"
    name = norm(" ".join([get(row, cols, "university"), get(row, cols, "location"), get(row, cols, "assignee")]))
    code = get(row, cols, "university_code").upper()
    if code and code in [c.upper() for c in fmap["geo_excluded_code_prefixes"]]:
        return "suspect", f"geography suspected: university code '{code}'"
    for kw in fmap["geo_excluded_name_keywords"]:
        if word_match(norm(kw), name):
            return "suspect", f"geography suspected: name matches '{kw}' (heuristic; human to confirm)"
    return "pass", ""


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main() -> int:
    ap = argparse.ArgumentParser(description="Ingest and filter a Deep Scout export (VC sourcing phase)")
    ap.add_argument("export")
    ap.add_argument("--out", required=True, help="Output dir, normally <deal>/sourcing")
    ap.add_argument("--map", default=str(DEFAULT_MAP))
    ap.add_argument("--confirmed-scope-map", action="store_true",
                    help="A human has confirmed knowledge/vc/scope-and-deep-scout-sectors.md; "
                         "only then are biotech tags killed rather than escalated")
    ap.add_argument("--max-age-years", type=int, default=None)
    ap.add_argument("--year-column", default="date")
    args = ap.parse_args()

    fmap = json.loads(Path(args.map).read_text(encoding="utf-8"))
    rows = read_rows(Path(args.export))
    if not rows:
        print("Export is empty.", file=sys.stderr)
        return 1
    cols = map_columns(list(rows[0].keys()), fmap)
    missing = [k for k, v in cols.items() if v is None]
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    kills, escal, suspects, survivors = [], [], [], []
    counts = [("raw", len(rows))]

    def record(bucket, row, reason, gate):
        bucket.append({"title": get(row, cols, "title"), "university": get(row, cols, "university"),
                       "sector": get(row, cols, "sector"), "gate": gate, "reason": reason})

    # 1. dedupe on (title, university)
    seen, deduped = set(), []
    for r in rows:
        key = (norm(get(r, cols, "title")), norm(get(r, cols, "university")))
        if key in seen and key != ("", ""):
            record(kills, r, "duplicate of an earlier row (same title and university)", "dedupe")
            continue
        seen.add(key)
        deduped.append(r)
    counts.append(("after dedupe", len(deduped)))

    # 2. geography (first: an excluded-country record should not clutter the scope escalations)
    after_geo = []
    for r in deduped:
        v, why = geo_verdict(r, cols, fmap)
        if v == "kill":
            record(kills, r, why, "geography")
        elif v == "suspect":
            record(suspects, r, why, "geography")
        else:
            after_geo.append(r)
    counts.append(("after geography (kills and suspects removed)", len(after_geo)))

    # 3. scope
    after_scope = []
    for r in after_geo:
        v, why = scope_verdict(r, cols, fmap, args.confirmed_scope_map)
        if v == "kill":
            record(kills, r, why, "scope")
        elif v == "escalate":
            record(escal, r, why, "scope")
        else:
            after_scope.append(r)
    counts.append(("after scope (kills removed; escalations held aside)", len(after_scope)))

    # 4. freshness (optional weight; here only flagged, never killed)
    stale = 0
    if args.max_age_years and cols.get(args.year_column) or (args.max_age_years and cols.get("date")):
        hdr = cols.get(args.year_column) or cols["date"]
        cutoff = date.today().year - args.max_age_years
        for r in after_scope:
            m = re.search(r"(19|20)\d{2}", r.get(hdr, "") or "")
            r["_stale"] = "yes" if (m and int(m.group(0)) < cutoff) else ""
            stale += 1 if r["_stale"] else 0
    survivors = after_scope
    counts.append(("survivors", len(survivors)))

    surv_fields = [c for c in (cols[k] for k in fmap["fields"] if cols[k])] + (["_stale"] if args.max_age_years else [])
    write_csv(out / "candidates.csv", survivors, surv_fields)
    write_csv(out / "kill-log.csv", kills, ["title", "university", "sector", "gate", "reason"])
    write_csv(out / "escalations.csv", escal, ["title", "university", "sector", "gate", "reason"])
    write_csv(out / "geography-suspected.csv", suspects, ["title", "university", "sector", "gate", "reason"])

    log = ["# Sourcing Filter Log", "",
           f"_Generated by engine/vc_deepscout_ingest.py from `{Path(args.export).name}` on {date.today().isoformat()}. "
           "All records are Tier 4 / unverified._", "",
           "## Counts at every stage", "", "| Stage | Count |", "|---|---|"]
    log += [f"| {k} | {v} |" for k, v in counts]
    log += ["", f"- Killed (see kill-log.csv): **{len(kills)}**",
            f"- Escalated to a human (escalations.csv): **{len(escal)}**",
            f"- Geography suspected, human to confirm (geography-suspected.csv): **{len(suspects)}**"]
    if args.max_age_years:
        log += [f"- Flagged stale (> {args.max_age_years} years; a weight, not a kill): **{stale}**"]
    log += ["", "## Reconciliation", "",
            f"raw {len(rows)} = survivors {len(survivors)} + killed {len(kills)} + escalated {len(escal)} + suspected {len(suspects)} "
            f"-> {'OK' if len(rows) == len(survivors) + len(kills) + len(escal) + len(suspects) else 'MISMATCH'}"]
    log += ["", "## Scope kills confirmed by a human mapping?",
            "Yes" if args.confirmed_scope_map else "**No.** Biotech/therapeutic matches were ESCALATED, not killed, "
            "until the sector table in `knowledge/vc/scope-and-deep-scout-sectors.md` is confirmed."]
    if missing:
        log += ["", "## Columns not found in this export (cost: those checks run on less evidence)", ""]
        log += [f"- `{m}`" for m in missing]
    (out / "filter-log.md").write_text("\n".join(log) + "\n", encoding="utf-8")

    print("\n".join(f"{k:<62}{v}" for k, v in counts))
    print(f"killed={len(kills)} escalated={len(escal)} suspected={len(suspects)}")
    print(f"Wrote candidates.csv, kill-log.csv, escalations.csv, geography-suspected.csv, filter-log.md to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
