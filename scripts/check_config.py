#!/usr/bin/env python3
"""Checks .upptimerc.yml, the one file here that is edited by hand.

- Every site has a name and an https URL, and no two share a name or a slug.
- Every site that already has recorded history is still listed under the same
  slug. Upptime makes the slug from the name, and its daily template update
  deletes the history, graphs and API files of any slug it no longer finds.
- With --live, every site answers 200, which is what the status page will ask it.

Usage: python3 scripts/check_config.py [--live] [--config PATH]
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys
import urllib.error
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent


def slug_of(site: dict) -> str:
    """Upptime's slug: the `slug` setting, or the name with dashes, where "KnowBall" is know-ball."""
    if site.get("slug"):
        return str(site["slug"]).strip()
    name = re.sub(r"([a-z\d])([A-Z])", r"\1 \2", str(site.get("name", "")))
    name = re.sub(r"([A-Z]+)([A-Z][a-z\d]+)", r"\1 \2", name)
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def config_problems(sites: list[dict], recorded: set[str]) -> list[str]:
    problems = []
    seen: set[str] = set()
    for site in sites:
        name, url, slug = site.get("name"), str(site.get("url", "")), slug_of(site)
        if not name:
            problems.append(f"a site has no name (url: {url or 'none'})")
            continue
        if not url.startswith("https://"):
            problems.append(f"{name}: url must be a public https address, got {url or 'nothing'}")
        if slug in seen:
            problems.append(f"{name}: another site already uses the slug {slug}")
        seen.add(slug)
    for slug in sorted(recorded - seen):
        problems.append(
            f"no site has the slug {slug}, so Upptime will delete its history; "
            f"after a rename, set `slug: {slug}` on the site; "
            f"to drop the site for good, delete history/{slug}.yml in the same change"
        )
    return problems


def live_problem(site: dict) -> str | None:
    request = urllib.request.Request(site["url"], headers={"User-Agent": "status-config-check"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            code = response.status
    except urllib.error.HTTPError as error:
        code = error.code
    except OSError as error:
        return f"{site['name']}: {site['url']} did not answer ({error})"
    print(f"{code} {site['name']} {site['url']}")
    return None if code == 200 else f"{site['name']}: {site['url']} answered {code}, expected 200"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--live", action="store_true", help="also request every site")
    parser.add_argument("--config", default=ROOT / ".upptimerc.yml", type=pathlib.Path)
    args = parser.parse_args()

    try:
        sites = (yaml.safe_load(args.config.read_text()) or {}).get("sites") or []
    except yaml.YAMLError as error:
        print(f"{args.config.name} does not parse: {error}")
        return 1
    recorded = {path.stem for path in (ROOT / "history").glob("*.yml")}
    problems = config_problems(sites, recorded) if sites else ["no sites are listed"]
    if args.live and not problems:
        problems = [problem for site in sites if (problem := live_problem(site))]
    for problem in problems:
        print(problem)
    print(f"{len(problems)} problem(s)" if problems else f"config: ok, {len(sites)} sites")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
