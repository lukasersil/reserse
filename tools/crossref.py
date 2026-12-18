#!/usr/bin/env python3
"""Return a bounded page of bibliographic matches from Crossref."""

import argparse
from datetime import datetime, timezone
import json
import sys
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


WORKS_URL = "https://api.crossref.org/works"


def extract_work(item):
    authors = []
    for author in item.get("author", []):
        individual = " ".join(
            part for part in (author.get("given"), author.get("family")) if part
        )
        name = author.get("name") or individual
        if name:
            authors.append(name)

    date_parts = item.get("issued", {}).get("date-parts", [[]])
    doi = item.get("DOI")
    return {
        "title": next(iter(item.get("title", [])), None),
        "authors": authors,
        "published": next(iter(date_parts), []),
        "container": next(iter(item.get("container-title", [])), None),
        "type": item.get("type"),
        "doi": doi,
        "url": f"https://doi.org/{doi}" if doi else item.get("URL"),
        "abstract": item.get("abstract"),
        "updates": item.get("updated-by", []) + item.get("update-to", []),
    }


def search(query, rows):
    parameters = urlencode({"query.bibliographic": query, "rows": rows})
    request = Request(
        f"{WORKS_URL}?{parameters}",
        headers={"Accept": "application/json", "User-Agent": "reserse-literatury/1.0"},
    )
    with urlopen(request, timeout=20) as response:
        message = json.load(response)["message"]

    records = [extract_work(item) for item in message["items"]]
    return {
        "source": "Crossref",
        "searched_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "request_url": request.full_url,
        "query": query,
        "total_matches_reported": message["total-results"],
        "returned_records": len(records),
        "records": records,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Vyhledej bibliografické záznamy v Crossref.")
    parser.add_argument("query", metavar="DOTAZ", help="Bibliografický dotaz")
    parser.add_argument("--rows", type=int, default=10, help="Počet záznamů od 1 do 50")
    args = parser.parse_args(argv)
    if not args.query.strip():
        parser.error("Vyhledávací dotaz musí obsahovat text.")
    if not 1 <= args.rows <= 50:
        parser.error("--rows musí být od 1 do 50.")

    try:
        result = search(args.query.strip(), args.rows)
    except (URLError, OSError, ValueError, KeyError, TypeError) as error:
        print(f"Crossref: vyhledávání se nepodařilo ({error}).", file=sys.stderr)
        return 1

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
