#!/usr/bin/env python3
"""Add new papers from OpenAlex to _data/publications.yml.

Run by the "Deploy Jekyll site to Pages" workflow on a weekly schedule. Any
papers found are proposed in a pull request so they can be reviewed before they
go live. It can also be run by hand:

    python3 scripts/update_publications.py --summary /tmp/summary.md

Only new papers are added. Existing entries are never edited or removed; papers
that look like a newer version of an existing entry (for example the published
version of an arXiv preprint) are listed in the summary for a manual update.
Uses only the Python standard library.
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

# OpenAlex author profile for "Mohammad Wardat (Oakland University)".
# https://openalex.org/A5004183493
AUTHOR_ID = "A5004183493"
DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "_data", "publications.yml")

# OpenAlex work types that count as publications.
ALLOWED_TYPES = {"article", "preprint", "book-chapter", "review", "letter"}
# Repositories that host datasets and replication packages, not papers.
SKIPPED_SOURCES = {"zenodo", "figshare", "osf preprints", "dryad", "mendeley data"}
SKIPPED_TITLE_PREFIXES = ("replication package", "supplementary material", "artifact for")


def fetch_works():
    params = {
        "filter": f"author.id:{AUTHOR_ID}",
        "sort": "publication_date:desc",
        "per-page": "200",
        "select": "id,title,publication_year,publication_date,type,doi,authorships,primary_location,biblio",
    }
    mailto = os.environ.get("OPENALEX_MAILTO")  # optional, for OpenAlex's "polite pool"
    if mailto:
        params["mailto"] = mailto
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={"User-Agent": "lab-website-publications-updater"})
    last_error = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)["results"]
        except Exception as error:  # network hiccup or rate limit
            last_error = error
            time.sleep(5 * (attempt + 1))
    raise SystemExit(f"OpenAlex request failed: {last_error}")


def normalize(title):
    return re.sub(r"[^a-z0-9]", "", (title or "").lower())


def source_name(work):
    source = (work.get("primary_location") or {}).get("source") or {}
    return (source.get("display_name") or "").strip().rstrip(".")


def is_preprint(work):
    return work.get("type") == "preprint" or "arxiv" in source_name(work).lower()


def is_paper(work):
    title = (work.get("title") or "").strip()
    if not title or work.get("type") not in ALLOWED_TYPES:
        return False
    if source_name(work).lower() in SKIPPED_SOURCES:
        return False
    if (work.get("doi") or "").lower().startswith("https://doi.org/10.5281/"):  # Zenodo DOIs
        return False
    return not title.lower().startswith(SKIPPED_TITLE_PREFIXES)


def short_name(display_name):
    """'Muhammad Anas Raza' -> 'MA Raza' (the style used in publications.yml)."""
    parts = [p for p in re.split(r"\s+", display_name.strip()) if p]
    if len(parts) < 2:
        return display_name.strip()
    given = [piece for p in parts[:-1] for piece in p.split("-") if piece]
    initials = "".join(piece[0].upper() for piece in given if piece[0].isalpha())
    return f"{initials} {parts[-1]}"


def venue(work):
    name = source_name(work)
    year = work.get("publication_year")
    if "arxiv" in name.lower():
        doi = work.get("doi") or ""
        arxiv_id = doi.lower().split("arxiv.")[-1] if "arxiv." in doi.lower() else ""
        return f"arXiv preprint arXiv:{arxiv_id}, {year}" if arxiv_id else f"arXiv preprint, {year}"
    biblio = work.get("biblio") or {}
    pieces = [name or "Unknown venue"]
    if biblio.get("first_page") and biblio.get("last_page"):
        pieces.append(f"{biblio['first_page']}–{biblio['last_page']}")
    pieces.append(str(year))
    return ", ".join(pieces)


def link(work):
    return work.get("doi") or work.get("id")


def yaml_string(value):
    return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"') + '"'


def entry_text(work):
    authors = ", ".join(short_name(a["author"]["display_name"]) for a in work.get("authorships", []))
    return (
        f"    - title: {yaml_string(work['title'].strip())}\n"
        f"      authors: {yaml_string(authors)}\n"
        f"      venue: {yaml_string(venue(work))}\n"
        f"      link: {yaml_string(link(work))}\n"
    )


def existing_titles(text):
    return {normalize(m) for m in re.findall(r'^\s*- title: "(.*)"\s*$', text, re.M)}


def insert_entries(text, year, entries):
    """Insert entries at the top of the given year's group, creating the group if needed."""
    group = re.search(rf"^- year: {year}\n  papers:\n", text, re.M)
    if group:
        return text[: group.end()] + entries + text[group.end():]
    new_group = f"- year: {year}\n  papers:\n{entries}\n"
    for match in re.finditer(r"^- year: (\d+)\n", text, re.M):
        if int(match.group(1)) < year:  # groups are newest first
            return text[: match.start()] + new_group + text[match.start():]
    return text.rstrip("\n") + "\n\n" + new_group


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data", default=DATA_FILE, help="path to publications.yml")
    parser.add_argument("--summary", help="write a Markdown summary (used as the pull request body)")
    args = parser.parse_args()

    with open(args.data, encoding="utf-8") as f:
        text = f.read()
    known = existing_titles(text)

    # Keep one version per title, preferring the published version over a preprint.
    best = {}
    for work in fetch_works():
        if not is_paper(work):
            continue
        key = normalize(work["title"])
        current = best.get(key)
        if current is None or (is_preprint(current) and not is_preprint(work)):
            best[key] = work

    new = [w for key, w in best.items() if key not in known]
    published_versions = [w for key, w in best.items() if key in known and not is_preprint(w)]
    preprint_entries = {
        normalize(t) for t, v in re.findall(r'^\s*- title: "(.*)"\n\s*authors: .*\n\s*venue: "(arXiv[^"]*)"', text, re.M)
    }
    updates = [w for w in published_versions if normalize(w["title"]) in preprint_entries]

    by_year = {}
    for work in sorted(new, key=lambda w: w.get("publication_date") or "", reverse=True):
        by_year.setdefault(work["publication_year"], []).append(work)
    for year in sorted(by_year):
        text = insert_entries(text, year, "".join(entry_text(w) for w in by_year[year]))

    if new:
        with open(args.data, "w", encoding="utf-8") as f:
            f.write(text)

    lines = []
    if new:
        lines.append(f"OpenAlex lists {len(new)} paper(s) that are not on the Publications page yet. "
                     "Please check the title, author names and venue of each before merging:\n")
        lines += [f"- **{w['title'].strip()}** ({w.get('publication_year')}), {source_name(w) or 'unknown venue'}: {link(w)}" for w in new]
    else:
        lines.append("No new papers found on OpenAlex.")
    if updates:
        lines.append("\nThese entries are listed as arXiv preprints, but OpenAlex now has a published version. "
                     "Consider updating their venue and link by hand:\n")
        lines += [f"- **{w['title'].strip()}**: {source_name(w)}, {link(w)}" for w in updates]
    lines.append(f"\nSource: https://openalex.org/{AUTHOR_ID}")
    summary = "\n".join(lines) + "\n"

    if args.summary:
        with open(args.summary, "w", encoding="utf-8") as f:
            f.write(summary)
    print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
