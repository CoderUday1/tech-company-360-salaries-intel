"""Map tech engineering levels side-by-side across Google, Amazon, Meta, Microsoft, Apple, Uber, Flipkart & Atlassian.

Maintained by ILoveResume — https://iloveresume.tech/intel/levels
"""
from __future__ import annotations
import argparse, sys

BANDS = [
    {"band": "Entry / SDE-1", "google": "L3", "amazon": "L4 (SDE I)", "meta": "E3", "microsoft": "59-60", "apple": "ICT2", "uber": "L3", "flipkart": "SDE-1", "atlassian": "P30"},
    {"band": "Mid / SDE-2", "google": "L4", "amazon": "L5 (SDE II)", "meta": "E4", "microsoft": "61-62", "apple": "ICT3", "uber": "L4", "flipkart": "SDE-2", "atlassian": "P40"},
    {"band": "Senior / SDE-3", "google": "L5", "amazon": "L6 (Senior)", "meta": "E5", "microsoft": "63-64", "apple": "ICT4", "uber": "L5A", "flipkart": "SDE-3", "atlassian": "P50"},
    {"band": "Staff Engineer", "google": "L6", "amazon": "L7 (Principal)", "meta": "E6", "microsoft": "65-66", "apple": "ICT5", "uber": "L5B", "flipkart": "SDE-4 / Staff", "atlassian": "P60"},
    {"band": "Senior Staff / Principal", "google": "L7", "amazon": "L8 (Sr Principal)", "meta": "E7", "microsoft": "67-68", "apple": "ICT6", "uber": "L6", "flipkart": "Architect", "atlassian": "P70"},
]


def map_level(query: str = "") -> dict:
    q = (query or "").strip().lower()
    matches = [row for row in BANDS if any(q in v.lower() for v in row.values())] if q else BANDS
    return {"query": query, "matches": matches or BANDS, "explorer_url": "https://iloveresume.tech/intel/levels"}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tech-level-mapper", description="Tech Level Equivalency Mapper (https://iloveresume.tech/intel/levels)")
    parser.add_argument("query", nargs="*", help="Level or band to search (e.g. L5, E5, SDE-3)")
    args = parser.parse_args(argv)
    res = map_level(" ".join(args.query))
    for row in res["matches"]:
        print(f"{row['band']:24} | Google {row['google']:3} | Amazon {row['amazon']:15} | Meta {row['meta']:3} | MSFT {row['microsoft']:5} | Flipkart {row['flipkart']}")
    print("\nLive US & India Salaries: https://iloveresume.tech/intel/salaries\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
