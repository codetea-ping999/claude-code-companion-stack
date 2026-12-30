#!/usr/bin/env python3
"""Read-only catalog and adoption planner. Never installs or runs upstream code."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import sys
from datetime import datetime

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT / "catalog.lock.json"
CATEGORIES = {"foundation", "workflow", "components", "orchestration", "mcp", "quality", "routing-ui"}
ROLES = {"core", "component-source", "ci", "reference", "process", "orchestrator", "memory", "browser", "docs", "code-nav", "test-hook", "usage", "router", "gui", "statusline"}
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")
EXCLUSIVE_REVIEW = {"process": "Overlapping development processes", "orchestrator": "Overlapping session managers", "gui": "Overlapping GUI control surfaces", "component-source": "Overlapping component registries"}

class InvalidCatalog(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise InvalidCatalog(message)


def load_catalog(path=CATALOG):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    validate(data)
    return data


def validate(data):
    require(isinstance(data, dict) and data.get("schema_version") == 1, "unsupported catalog schema")
    require(isinstance(data.get("verified_at_utc"), str), "missing timestamp")
    try:
        require(datetime.fromisoformat(data["verified_at_utc"]).utcoffset() is not None, "timestamp lacks timezone")
    except ValueError as e:
        raise InvalidCatalog("invalid timestamp") from e
    require(isinstance(data.get("verification_scope"), str) and bool(data["verification_scope"].strip()), "missing scope")
    items = data.get("items")
    require(isinstance(items, list) and len(items) == 25, "expected 25 catalog entries")
    ids, repos = set(), set()
    for r in items:
        require(isinstance(r, dict), "entry must be an object")
        for key in ("id", "repository", "url", "branch", "commit", "readme_path", "license", "license_note", "origin", "category", "role", "summary_en", "summary_ja", "caution_en", "caution_ja", "verification"):
            require(isinstance(r.get(key), str) and bool(r[key].strip()) and not any(ord(c) < 32 for c in r[key]), f"invalid field: {key}")
        require(ID.fullmatch(r["id"]) and r["id"] not in ids, "invalid or duplicate id")
        require(REPO.fullmatch(r["repository"]) and all(part not in {".", ".."} for part in r["repository"].split("/")) and r["repository"].lower() not in repos, "invalid or duplicate repository")
        require(r["url"] == f'https://github.com/{r["repository"]}', "unexpected upstream URL")
        require(SHA.fullmatch(r["commit"]), "invalid pinned SHA")
        require(re.fullmatch(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", r["readme_path"]) and all(part not in {".", ".."} for part in r["readme_path"].split("/")), "invalid README path")
        require(r["origin"] in {"anthropic", "external"}, "invalid origin")
        require((r["origin"] == "anthropic") == r["repository"].lower().startswith("anthropics/"), "origin mismatch")
        require(r["category"] in CATEGORIES and r["role"] in ROLES, "invalid category/role")
        require(type(r.get("stage")) is int and 1 <= r["stage"] <= 4, "invalid stage")
        require(type(r.get("archived")) is bool, "invalid archived state")
        require(r["verification"] == "source-metadata-and-readme-only", "invalid verification claim")
        ids.add(r["id"]); repos.add(r["repository"].lower())
    profiles = data.get("profiles")
    require(isinstance(profiles, dict) and bool(profiles), "missing profiles")
    for name, profile in profiles.items():
        require(ID.fullmatch(name) and isinstance(profile, dict), "invalid profile")
        for key in ("description_en", "description_ja"):
            require(isinstance(profile.get(key), str) and bool(profile[key].strip()), "missing profile description")
        selected = profile.get("items")
        require(isinstance(selected, list) and bool(selected) and all(isinstance(x, str) and x in ids for x in selected) and len(selected) == len(set(selected)), "invalid profile selection")
    return data


def select(data, category=None, origin=None):
    return [r for r in data["items"] if (category is None or r["category"] == category) and (origin is None or r["origin"] == origin)]


def make_plan(data, profile, additions=()):
    if profile not in data["profiles"]:
        raise InvalidCatalog("unknown profile")
    index = {r["id"]: r for r in data["items"]}
    wanted = list(dict.fromkeys([*data["profiles"][profile]["items"], *additions]))
    if any(x not in index for x in wanted):
        raise InvalidCatalog("unknown component ID")
    selected = sorted((index[x] for x in wanted), key=lambda r: r["stage"])
    warnings = []
    for role, label in EXCLUSIVE_REVIEW.items():
        members = [r["id"] for r in selected if r["role"] == role]
        if len(members) > 1:
            warnings.append({"type": "overlap-review", "message": label, "components": members})
    for row in selected:
        if row["archived"]:
            warnings.append({"type": "archived", "message": "Archived: evaluate maintenance before adoption", "components": [row["id"]]})
        if row["license"] in {"AGPL-3.0", "NOASSERTION", "UNDETERMINED"} or row["id"] == "serena":
            warnings.append({"type": "license-review", "message": "Inspect exact component license before reuse or distribution", "components": [row["id"]]})
    return {"profile": profile, "description": data["profiles"][profile], "mode": "review-only-no-execution", "components": selected, "warnings": warnings, "gate": "Review source and exact package, use isolated trial, measure benefit, obtain approval before production adoption."}


def readme_url(row):
    return f'{row["url"]}/blob/{row["commit"]}/{row["readme_path"]}'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="validate the checked-in snapshot")
    ls = sub.add_parser("list", help="list or filter components")
    ls.add_argument("--category", choices=sorted(CATEGORIES))
    ls.add_argument("--origin", choices=["anthropic", "external"])
    ls.add_argument("--json", action="store_true")
    show = sub.add_parser("show", help="show source and review notes")
    show.add_argument("id")
    show.add_argument("--json", action="store_true")
    plan = sub.add_parser("plan", help="produce a non-executing adoption plan")
    plan.add_argument("--profile", required=True)
    plan.add_argument("--add", action="append", default=[], metavar="ID")
    plan.add_argument("--json", action="store_true")
    sub.add_parser("profiles", help="list available profiles")
    args = parser.parse_args(argv)
    try:
        data = load_catalog()
        if args.command == "validate":
            print(f'PASS: {len(data["items"])} records; {len(data["profiles"])} profiles. Metadata only.')
        elif args.command == "profiles":
            for name, p in data["profiles"].items():
                print(f'{name:14} {p["description_en"]}')
        elif args.command == "list":
            rows = select(data, args.category, args.origin)
            if args.json: print(json.dumps(rows, ensure_ascii=False, indent=2))
            else:
                for r in rows: print(f'{r["id"]:34} {r["category"]:14} {r["summary_en"]}')
        elif args.command == "show":
            r = next((r for r in data["items"] if r["id"] == args.id), None)
            if r is None: raise InvalidCatalog("unknown component ID")
            if args.json: print(json.dumps(r, ensure_ascii=False, indent=2))
            else:
                print(f'{r["repository"]}\n{r["summary_en"]}\n{r["summary_ja"]}\n{readme_url(r)}\nLicense: {r["license"]} ({r["license_note"]})\nReview: {r["caution_en"]}\n確認: {r["caution_ja"]}\nVerification: README and metadata only.')
        elif args.command == "plan":
            p = make_plan(data, args.profile, args.add)
            if args.json: print(json.dumps(p, ensure_ascii=False, indent=2))
            else:
                print(f'{p["profile"]}: REVIEW ONLY — no installation or execution')
                for r in p["components"]:
                    print(f'  {r["stage"]}. {r["id"]} — {r["caution_en"]}\n     {readme_url(r)}')
                for w in p["warnings"]: print(f'  REVIEW [{w["type"]}] {w["message"]}: {", ".join(w["components"])}')
                print(p["gate"])
        return 0
    except (OSError, ValueError, TypeError, KeyError) as e:
        print(f'Error: {e}', file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
